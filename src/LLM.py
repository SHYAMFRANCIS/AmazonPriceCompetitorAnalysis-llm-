from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")
OLLAMA_TEMPERATURE = float(os.getenv("OLLAMA_TEMPERATURE", "0.3"))


def get_llm() -> ChatOllama:
    return ChatOllama(
        base_url=OLLAMA_BASE_URL,
        model=OLLAMA_MODEL,
        temperature=OLLAMA_TEMPERATURE,
    )


def analyze_product(asin: str, domain: str, geo: str) -> str:
    llm = get_llm()
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an Amazon product analyst. Analyze the given product and provide insights."),
        ("human", "Analyze Amazon product ASIN {asin} on {domain} for zip code {geo}. "
                   "Provide: 1) Estimated price range 2) Key features 3) Target audience 4) Strengths and weaknesses"),
    ])
    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"asin": asin, "domain": domain, "geo": geo})


def get_competitor_insights(asin: str, domain: str, geo: str) -> str:
    llm = get_llm()
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an Amazon competitive intelligence analyst."),
        ("human", "For Amazon product ASIN {asin} on {domain} (market {geo}), "
                   "provide competitor insights: 1) Competitor ASINs in same category "
                   "2) Pricing comparison 3) Differentiation advantages 4) Recommendations to win Buy Box"),
    ])
    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"asin": asin, "domain": domain, "geo": geo})
