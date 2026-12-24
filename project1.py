from pathlib import Path
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import Dict, Any
from langchain.tools import tool
from tavily import TavilyClient
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv(Path(__file__).resolve().parent / "lca-lc-foundations" / "example.env")

tavily_client = TavilyClient()

@tool(description = "Search the web for information")
def web_search(query:str)-> Dict[str, Any]:
    return tavily_client.search(query)
