# 📈 Financial Market Visualizer (Stock Dashboard)

An interactive Streamlit dashboard that pulls live financial time-series data and visualizes moving-average trends across multiple tickers.

## 📊 Core Features

- **Live Data Ingestion** — fetches real-time and historical price data via the `yfinance` API
- **Moving Average Indicators** — automated SMA/EMA overlays to track volatility and momentum
- **Multi-Ticker Comparison** — compare price trends across multiple stocks side-by-side
- **Responsive Data Fetching** — optimized API calls for a smooth, production-ready interface

## 🗄️ SQL Layer

Live API calls alone don't demonstrate database skills, and your resume lists SQL (T-SQL) as a core skill. This project caches fetched price history in a local SQLite database instead of holding it only in memory — faster on repeat queries, and it gives you real SQL to point to in an interview.

Run it once to set up:
```bash
sqlite3 stock_data.db < sql/schema.sql
python db_loader.py
```

## 📁 Project Structure

```
Stock-Graph/
├── Stock_price_comparison.py
├── Stock_price.py 
├── db_loader.py         
├── sql/
│   ├── schema.sql          
└── requirements.txt
```

## 🛠 Tech Stack

- **Language:** Python
- **Data & API:** yfinance, Pandas
- **Database:** SQLite (above)
- **Interface:** Streamlit
- **Charting:** Streamlit native charts

## 🚀 How to Run

```bash
git clone https://github.com/Amoghrajkrishnatrey/Stock-Graph.git
cd Stock-Graph
pip install -r requirements.txt
streamlit run Stock_price_comparison.py
```

## 📸 Demo

<img width="960" height="564" alt="Screenshot 2026-07-19 014339" src="https://github.com/user-attachments/assets/59087b19-a341-4d58-ade8-f98af153044a" />

## 🔭 Next Steps

- Add price alerts when a stock crosses its moving average
- Deploy live on Streamlit Community Cloud

---
*Built by Amogh Raj Krishnatrey*
