import yfinance as yf
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# -------------------------------
# 1. Fetch Data
# -------------------------------
ticker = "^NSEI"  # You can change to BANKNIFTY, stocks etc.
df = yf.download("^NSEI", period="6mo", interval="1d", auto_adjust=True)

# Fix structure
df = df.dropna()
df.columns = df.columns.get_level_values(0) if isinstance(df.columns, pd.MultiIndex) else df.columns
# -------------------------------
# 2. Calculate Returns
# -------------------------------
df['log_return'] = np.log(df['Close'] / df['Close'].shift(1))

# -------------------------------
# 3. Calculate RV
# -------------------------------
def realized_volatility(data, window):
    return data['log_return'].rolling(window).std() * np.sqrt(252)*100

df['RV_5'] = realized_volatility(df, 5)
df['RV_10'] = realized_volatility(df, 10)
df['RV_20'] = realized_volatility(df, 20)

# -------------------------------
# 4. Build Dashboard
# -------------------------------
fig = make_subplots(
    rows=3, cols=1,
    shared_xaxes=True,
    vertical_spacing=0.05,
    subplot_titles=("Price", "Returns", "Realized Volatility")
)

# Price Chart
fig.add_trace(
    go.Scatter(x=df.index, y=df['Close'], name="Price"),
    row=1, col=1
)

# Returns
fig.add_trace(
    go.Bar(x=df.index, y=df['log_return'], name="Log Returns"),
    row=2, col=1
)

# RV Lines
fig.add_trace(go.Scatter(x=df.index, y=df['RV_5'], name="RV 5D"), row=3, col=1)
fig.add_trace(go.Scatter(x=df.index, y=df['RV_10'], name="RV 10D"), row=3, col=1)
fig.add_trace(go.Scatter(x=df.index, y=df['RV_20'], name="RV 20D"), row=3, col=1)

# Layout
fig.update_layout(
    title=f"Realized Volatility Dashboard - {ticker}",
    height=900,
    template="plotly_dark"
)

fig.show()