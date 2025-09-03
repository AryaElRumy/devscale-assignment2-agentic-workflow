from utils import tavily_client
from utils import openai_client
import json
from loguru import logger

def generate_cheatsheet_from_company_website(company_website: str):

    response = tavily_client.extract(
    urls=[company_website, f"{company_website}/about", f"{company_website}/about-us"],
    format="text"
)
    results = response.get("results")

    SYSTEM_PROMPT = """
    Buatkan cheatsheet mengenai visi misi perusahaan, values perusahaan, product/services yang dijual/dilakukan perusahaan dan semua hal penting yang menurut kamu perlu diketahui calon karyawan.
    #PENTING
    Jangan mengubah visi, misi, dan core perusahaan, instead buat section terpisah untuk menganalisis visi misi dan core values perusahaan dengan bahasa yang santai dan mudah dipahami.
    Utamakan data yang di dapat dari alamat /about atau /about-us untuk informasi tentang perusahaan
    """

    res = openai_client.chat.completions.create(
        model="gpt-4.1",
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": json.dumps(results)},
        ],
    )

    return res.choices[0].message.content

generate_cheatsheet_from_company_website_def = {
    "type": "function",
    "function": {
        "name": "generate_cheatsheet_from_company_website",
        "description": "generate cheatsheet from company website",
        "parameters": {
            "type": "object",
            "properties": {
                "company_website": {
                    "type": "string",
                    "description": "the company website to extract for",
                },
            },
            "required": ["company_website"],
        },
    }
}