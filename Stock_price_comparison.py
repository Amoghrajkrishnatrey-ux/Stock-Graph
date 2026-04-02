import streamlit as st
import yfinance as yf

# Title of  Dashboard
st.title("📈 Stock Price Dashboard")

# Stock's List and their ticker symbols
stock_list = ["AAPL", "MSFT", "GOOGL", "NVDA", "AMD"] # Tech and Semiconductor Stocks

# Selecting Stock
ticker = st.selectbox("Select Stock", stock_list)

# Select Time Period
period = st.selectbox(
    "Select Period",
    ["1mo", "3mo", "6mo", "1y"]
)

# Download Data for Single Stock
data = yf.download(ticker, period=period)

if data.empty:
    data = yf.download(ticker, start="2023-01-01", end="2024-01-01")

st.subheader(f"{ticker} Closing Price")
st.line_chart(data["Close"])

# Showing Raw Data 
if st.checkbox("Show Raw Data"):
    st.write(data)

# Comparing Multiple Stocks
st.subheader("📊 Compare Multiple Stocks")

selected_stocks = st.multiselect(
    "Select Stocks to Compare",
    stock_list
)

if selected_stocks:
    compare_data = yf.download(selected_stocks, period="6mo")["Close"]

    if compare_data.empty:
        st.error("No data for selected stocks")
    else:
        st.line_chart(compare_data)
    compare_data = yf.download(selected_stocks, period="6mo")["Close"]
    st.line_chart(compare_data)

