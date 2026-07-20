from src.LLM import analyze_product, get_competitor_insights


def run_analysis(asin: str, domain: str, geo: str) -> dict:
    product_analysis = analyze_product(asin, domain, geo)
    competitor_analysis = get_competitor_insights(asin, domain, geo)
    return {
        "product_analysis": product_analysis,
        "competitor_insights": competitor_analysis,
    }
