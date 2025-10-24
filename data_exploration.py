"""
S&P 500 Metrics Visualization

This module fetches daily S&P 500 stock data, calculates key metrics, and provides
functions for investment simulation and Plotly visualizations.
"""

# --- Import Required Libraries ---
import pandas as pd
import yfinance as yf
import requests
import plotly.graph_objects as go
from plotly.subplots import make_subplots


def get_sp500_tickers():
    """
    Fetches the current S&P 500 tickers and company names from Wikipedia.

    Returns:
        dict: {ticker: company_name}
    """
    wiki_url = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"

    # Use requests with a browser-like User-Agent
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/116.0.0.0 Safari/537.36"
    }
    response = requests.get(wiki_url, headers=headers)
    response.raise_for_status()

    sp500_df = pd.read_html(response.text)[0]
    return sp500_df[['Symbol', 'Security']].set_index('Symbol')['Security'].to_dict()


def simulate_investment(close, monthly_investment, months):
    """
    Simulate investing a fixed amount monthly into a stock over a user-specified period.

    Parameters:
        close (pd.Series): Daily closing prices
        monthly_investment (float): Monthly contribution from user input
        months (int): Number of months to simulate

    Returns:
        float: Estimated portfolio value at the end
    """
    daily_returns = close.pct_change().dropna()
    avg_monthly_return = (1 + daily_returns.mean()) ** 21 - 1  # Approx 21 trading days per month
    portfolio_value = 0
    for _ in range(months):
        portfolio_value = portfolio_value * (1 + avg_monthly_return) + monthly_investment
    return portfolio_value


def create_stock_fig(ticker="^GSPC", start_date=None, end_date=None):
    """
    Downloads stock data for a given ticker, calculates metrics, and returns a Plotly figure.

    Parameters:
        ticker (str): Stock ticker
        start_date (str): Start date in "YYYY-MM-DD" format
        end_date (str, optional): End date in "YYYY-MM-DD" format

    Returns:
        fig (plotly.graph_objects.Figure): Plotly dual-axis chart
        close (pd.Series): Daily closing prices
    """
    if start_date is None:
        ticker_info = yf.Ticker(ticker).history(period='max')
        if not ticker_info.empty:
            start_date = ticker_info.index[0].strftime("%Y-%m-%d")
        else:
            start_date = "2000-01-01"

    data = yf.download(ticker, start=start_date, end=end_date, auto_adjust=True)

    if hasattr(data.columns, 'get_level_values'):
        data.columns = data.columns.get_level_values(0)

    close = data["Close"]

    # --- Metrics ---
    daily_returns = close.pct_change()
    moving_average_30 = close.rolling(window=30).mean()
    moving_average_90 = close.rolling(window=90).mean()
    volatility_30 = daily_returns.rolling(window=30).std() * 100
    cumulative_return = (1 + daily_returns).cumprod() - 1

    metrics_df = pd.DataFrame({
        "Close": close,
        "MA_30": moving_average_30,
        "MA_90": moving_average_90,
        "Volatility_30": volatility_30,
        "Cumulative_Return": cumulative_return
    })
    metrics_df.dropna(inplace=True)

    # --- Create Figure ---
    fig = make_subplots(specs=[[{"secondary_y": True}]])

    # Primary y-axis
    fig.add_trace(go.Scatter(x=metrics_df.index, y=metrics_df["Close"], mode="lines", name="Close"))
    fig.add_trace(go.Scatter(x=metrics_df.index, y=metrics_df["MA_30"], mode="lines", name="MA 30"))
    fig.add_trace(go.Scatter(x=metrics_df.index, y=metrics_df["MA_90"], mode="lines", name="MA 90"))

    # Secondary y-axis
    fig.add_trace(go.Scatter(x=metrics_df.index, y=metrics_df["Volatility_30"], mode="lines",
                             name="Volatility (30D)", line=dict(dash="dot")), secondary_y=True)
    fig.add_trace(go.Scatter(x=metrics_df.index, y=metrics_df["Cumulative_Return"], mode="lines",
                             name="Cumulative Return", line=dict(dash="dash")), secondary_y=True)

    # Metric dropdown
    fig.update_layout(
        updatemenus=[{
            "buttons": [
                {"label": "Show All Metrics", "method": "update",
                 "args": [{"visible": [True, True, True, True, True]}, {"title": "All Metrics"}]},
                {"label": "Price Only", "method": "update",
                 "args": [{"visible": [True, True, True, False, False]}, {"title": "Price Metrics"}]},
                {"label": "Volatility & Cumulative Return", "method": "update",
                 "args": [{"visible": [False, False, False, True, True]}, {"title": "Volatility / Cumulative Return"}]}
            ],
            "direction": "down",
            "showactive": True
        }]
    )

    # Date range selector
    fig.update_xaxes(
        rangeselector=dict(
            buttons=list([
                dict(count=1, label="1M", step="month", stepmode="backward"),
                dict(count=6, label="6M", step="month", stepmode="backward"),
                dict(count=1, label="1Y", step="year", stepmode="backward"),
                dict(step="all", label="All")
            ])
        ),
        rangeslider=dict(visible=True),
        type="date"
    )

    # Layout
    fig.update_layout(
        title=f"{ticker} Metrics",
        xaxis_title="Date",
        yaxis_title="Price",
        legend_title="Metrics",
        template="plotly_white",
        margin=dict(b=100)
    )
    fig.update_yaxes(title_text="Price", secondary_y=False)
    fig.update_yaxes(title_text="Volatility / Cumulative Return", secondary_y=True)

    return fig, close
