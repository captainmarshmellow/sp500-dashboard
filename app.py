import streamlit as st
from data_exploration import get_sp500_tickers, create_stock_fig, simulate_investment
import pandas as pd

st.set_page_config(page_title="S&P 500 Metrics Dashboard", layout="wide")

# --- Header ---
st.title("S&P 500 Metrics Dashboard")
st.markdown("""
This dashboard visualizes S&P 500 performance metrics:

- 30 & 90-day moving averages
- 30-day volatility
- Cumulative returns

Use the controls in the sidebar to adjust the stock, time range, or simulate investments.
""")

# --- Sidebar Controls ---
st.sidebar.header("Dashboard Controls")

# Fetch tickers
with st.spinner("Fetching S&P 500 tickers..."):
    sp500_tickers = get_sp500_tickers()
    tickers_list = sorted(sp500_tickers.keys())

# Type-ahead search for ticker
ticker_search = st.sidebar.text_input("Search Ticker / Company")
if ticker_search:
    filtered_tickers = [t for t in tickers_list if ticker_search.upper() in t or ticker_search.lower() in sp500_tickers[t].lower()]
    if not filtered_tickers:
        st.sidebar.warning("No matching ticker found. Showing all tickers.")
        filtered_tickers = tickers_list
else:
    filtered_tickers = tickers_list

selected_ticker = st.sidebar.selectbox(
    "Select Stock", filtered_tickers, format_func=lambda x: f"{x} - {sp500_tickers[x]}"
)

# Date range
start_date = st.sidebar.date_input("Start Date", value=pd.to_datetime("2020-01-01"))
end_date = st.sidebar.date_input("End Date", value=pd.to_datetime("today"))

# Optional: simulate investment
st.sidebar.header("Investment Simulator")
monthly_investment = st.sidebar.number_input("Monthly Investment (£)", min_value=0.0, value=100.0)
months = st.sidebar.number_input("Number of Months", min_value=1, value=12)

# --- Main Dashboard ---
with st.spinner(f"Loading data for {selected_ticker}..."):
    fig, close_prices = create_stock_fig(
        selected_ticker,
        start_date=start_date.strftime("%Y-%m-%d"),
        end_date=end_date.strftime("%Y-%m-%d")
    )

st.plotly_chart(fig, use_container_width=True)

# --- Tip Below Slider ---
st.markdown(
    '<div style="text-align:center; color: gray; font-size:12px; margin-top:20px;">'
    '💡 Tip: Adjust the sliders to zoom in/out on specific time periods'
    '</div>',
    unsafe_allow_html=True
)

# --- Investment Simulation ---
portfolio_value = simulate_investment(close_prices, monthly_investment, months)
st.subheader("Investment Simulation")
st.markdown(
    f"Investing **£{monthly_investment:.2f}** per month for **{months} months** in **{selected_ticker}** "
    f"would result in an estimated portfolio value of **£{portfolio_value:,.2f}**."
)
