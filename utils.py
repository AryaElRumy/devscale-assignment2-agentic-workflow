from dotenv import load_dotenv
from openai import OpenAI
import os
from tavily import TavilyClient

load_dotenv()

openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
tavily_client = TavilyClient(os.getenv("TAVILY_API_KEY"))
