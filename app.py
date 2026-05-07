import streamlit as st
import yfinance as yf
import plotly.express as px
from dotenv import load_dotenv
import os
from src.llm_engine import analyze_document
from src.data_loader import extract_text_from_pdf

load_dotenv()

st.set_page_config(page_title="FinGPT Analyzer", layout="wide")
st.title("FinGPT: Document & Market Intelligence")

with st.sidebar:
    ticker = st.text_input("Enter Ticker", value="AAPL")
    uploaded_file = st.file_uploader("Upload Annual Report (PDF)", type="pdf")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader(f"{ticker} Price Analysis")
    stock_data = yf.Ticker(ticker)
    data = stock_data.history(period="1y").reset_index()
    
    if not data.empty:
        fig = px.line(data, x="Date", y="Close", title=f"{ticker} Closing Price")
        st.plotly_chart(fig)
    else:
        st.error("Failed to load ticker data.")

with col2:
    st.subheader("AI Financial Summary")
    if uploaded_file is not None:
        if not os.getenv("GOOGLE_API_KEY") or os.getenv("GOOGLE_API_KEY") == "your_gemini_api_key_here":
            st.error("Please set your GOOGLE_API_KEY in the .env file.")
        else:
            text = extract_text_from_pdf(uploaded_file)
            with st.spinner("AI is analyzing...") :
                try:
                    summary = analyze_document(text)
                    st.write(summary)
                except Exception as e:
                    st.error(f"Error analyzing document: {e}")
    else:
        st.info("Upload a PDF to see AI insights.")
