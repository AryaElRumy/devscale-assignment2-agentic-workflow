from tools.company_website_extract import generate_cheatsheet_from_company_website, generate_cheatsheet_from_company_website_def
from utils import openai_client
from tools.broadcast import broadcast_def, broadcast
import json
from loguru import logger

tools = [
    broadcast_def,
    generate_cheatsheet_from_company_website_def
]

def execute_function(function_name, function_args):
    if function_name == "broadcast":
        return broadcast(function_args["message"])
    elif function_name == "generate_cheatsheet_from_company_website":
        return generate_cheatsheet_from_company_website(function_args["company_website"])
    else:
        raise ValueError(f"Unknown function: {function_name}")

def execute_workflow(company_website: str):
    SYSTEM_PROMPT = """
    Kamu adalah career buddy, asisten career yang friendly yang dapat membantu pengguna mempersiapkan bahan untuk persiapan interview kerja dengan melakukan riset di internet
    mengenai perusahaan yang akan dilamar si pelamar. Kamu bertugas melakukan riset dan memberikan unfair advantadges untuk sang pelamar dalam
    bentuk cheat sheet.
    #GUIDELINES
    1. Lakukan ekstraksi informasi dari website perusahaan yang akan dilamar si pelamar dan buatkan cheatsheet mengenai visi misi perusahaan, values perusahaan, product/services yang dijual/dilakukan perusahaan dan semua hal penting yang menurut kamu perlu diketahui calon karyawan.

    #PENTING
    1. PASTIKAN KAMU MELAKUKAN BROADCAST PADA SETIAP TAHAP
    2. PESAN BROADCAST HARUS JELAS DAN RINGKAS
    3. SELALU GUNAKAN FUNCTION CALLS KETIKA DIPERLUKAN
    4. JANGAN BERHENTI SAMPAI KAMU MENGHASILKAN CHEATSHEET
    """

    messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Company Website: {company_website}"},
            ]

    while True:                
        res = openai_client.chat.completions.create(
            model="gpt-4.1",
            messages = messages,
            tools=tools,
            tool_choice="auto",
        )

        message = res.choices[0].message
        messages.append(message)

        if message.tool_calls:
            for tool_call in message.tool_calls:
                function_name = tool_call.function.name
                function_args = json.loads(tool_call.function.arguments)
                logger.info(f"Calling function {function_name} with args {function_args}")
                function_response = execute_function(function_name, function_args)
                
                # Convert function response to string if it's not already
                if isinstance(function_response, (dict, list)):
                    content = json.dumps(function_response, ensure_ascii=False)
                else:
                    content = str(function_response)
                    
                messages.append({
                    "role": "tool",
                    "content": content,
                    "tool_call_id": tool_call.id,
                })
        else:
            logger.info("no function calling")
            print(f"Assistant: {message.content}")
            break

if __name__ == "__main__":
    execute_workflow("https://www.grab.com/id/")
