import sqlite3
import yfinance as yf
import pandas as pd

DB_PATH = r"C:\A projects\Financial Market Visualizer\stock_data.db"
TICKERS = ["AAPL", "GOOGL", "MSFT", "NVDA", "AMD"]

conn = sqlite3.connect(DB_PATH)

def load_ticker(ticker):
    data = yf.download(ticker, period="6mo")
    
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)
    
    data = data.reset_index()
    data.columns = [c.lower() for c in data.columns]
    
    data = data.rename(columns={'date': 'trade_date'})
    data['ticker'] = ticker
    
    cols = ['ticker', 'trade_date', 'open', 'high', 'low', 'close', 'volume']
    data = data[cols]
    
    data.to_sql('stock_prices', conn, if_exists='append', index=False)
    conn.commit()

for ticker in TICKERS:
    load_ticker(ticker)

conn.close()