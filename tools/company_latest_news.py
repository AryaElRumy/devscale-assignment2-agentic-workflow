from utils import tavily_client
from utils import openai_client
import json
from loguru import logger
from datetime import datetime, timedelta

def search_news(keyword: str):
    response = tavily_client.search(
        query=f"Search for any news about {keyword}",
        include_answer="basic",
        search_depth="advanced",
        max_results=5,
        include_raw_content="text",
        start_date=(datetime.now().replace(day=1) - timedelta(days=90)).strftime("%Y-%m-%d"),
        end_date=datetime.now().strftime("%Y-%m-%d"),
        country="indonesia"
    )
    results = response.get("results")

    SYSTEM_PROMPT = """
    Cek semua informasi penting dari hasil pencarian berita dan ekstrak semua informasi penting dari setiap berita yang mungkin
    bisa berguna saat interview.
    #GUIDELINES
    1. Cek semua informasi penting dari setiap berita, termasuk judul, isi, dan sumber.
    2. Organisasikan informasi yang diekstrak menjadi format yang mudah dipahami, seperti bullet points atau tabel.
    3. Jaga kualitas informasi yang diekstrak, pastikan tidak ada informasi yang salah atau tidak relevan.
    4. Apabila informasi yang didapatkan tidak ada yang relevan, maka berikan penjelasan bahwa tidak ada informasi yang relevan 3 bulan terakhir.
    """

    res = openai_client.chat.completions.create(
        model="gpt-4.1",
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": json.dumps(results)},
        ],
    )

    return res.choices[0].message.content

search_news_def = {
    "type": "function",
    "function": {
        "name": "search_news",
        "description": "search news about a keyword",
        "parameters": {
            "type": "object",
            "properties": {
                "keyword": {
                    "type": "string",
                    "description": "the keyword to search for",
                },
            },
            "required": ["keyword"],
        },
    }
}