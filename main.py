import streamlit as st
from src.services import run_analysis

def reader_header():
    st.title("Amazon Competitor Analysis")
    st.caption("Enter your ASIN to get product insights")

def reader_input():
    asin = st.text_input("ASIN", placeholder="eg., B0B1MZ5K6L")
    geo = st.text_input("Zip/Postal Code", placeholder="eg., 10001")
    domain = st.selectbox(
        "Domain",
        [
            "com", "co.uk", "de", "fr", "it", "es",
            "ca", "in", "com.mx", "br", "com.au",
        ]
    )
    return asin.strip(), geo.strip(), domain

def display_results(results: dict):
    st.subheader("Product Analysis")
    st.markdown(results["product_analysis"])

    st.subheader("Competitor Insights")
    st.markdown(results["competitor_insights"])

def main():
    st.set_page_config(
        page_title="Amazon Competitor Analysis",
        page_icon="🛡️",
        layout="centered",
    )
    reader_header()
    asin, geo, domain = reader_input()

    if st.button("Analyze", type="primary", disabled=not asin):
        with st.spinner("Running analysis via local Ollama..."):
            results = run_analysis(asin, domain, geo)
        display_results(results)

if __name__ == "__main__":
    main()
