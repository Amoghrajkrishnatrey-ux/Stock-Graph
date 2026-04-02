import streamlit as st 
import yfinance as yf
import pandas as pd

st.write("""
## Simple Stock Price App

Shown are the stock closing price and volume of Google!
         
""")

tickerSymbol = 'GOOGL'
tickerData = yf.Ticker(tickerSymbol)
tickerDf = tickerData.history(start='2004-08-19', end='2026-01-01')

st.line_chart(tickerDf.Close)
st.line_chart(tickerDf.Volume)

st.write("""
# Simple Stock Price App

Shown are the stock closing price and volume of Apple!
         
""")

tickerSymbol = 'AAPL'
tickerData = yf.Ticker(tickerSymbol)
tickerDf = tickerData.history(start='1980-12-12', end='2026-01-01')

st.line_chart(tickerDf.Close)
st.line_chart(tickerDf.Volume)