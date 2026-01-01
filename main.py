import streamlit as st

def reader_header():
    st.title("Amazon Competitor Analysis")
    st.caption("Enter your ASIN to get product insights")

def reader_input():
    asin = st.text_input("ASIN", placeholder="eg., B0B1MZ5K6L")
    geo = st.text_input("Zip/Postal Code", placeholder="eg., 10001")
    domain = st.selectbox(
        "Domain",
        [
            "com",
            "co.uk",
            "de",
            "fr",
            "it",
            "es",
            "ca",
            "in",
            "com.mx",
            "br",
            "com.au"
        ]
    )
    return asin.strip(), geo.strip(), domain

def main():
    st.set_page_config(
        page_title="Amazon Competitor Analysis",
        page_icon="🛡️",
        layout="centered"
    )
    reader_header()
    asin, geo, domain = reader_input()

    # Optional: Display inputs for testing
    if asin:
        st.success(f"ASIN: {asin}, GEO: {geo}, DOMAIN: {domain}")

if __name__ == "__main__":
    main()
