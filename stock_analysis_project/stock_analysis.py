
# stock_analysis.py

import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Settings
sns.set(style='darkgrid')
ticker = 'AAPL'  # Change to any stock symbol you like

# Download historical data
data = yf.download(ticker, start='2020-01-01', end='2024-12-31')
print("Data Sample:")
print(data.head())

# Plot Closing Price
plt.figure(figsize=(10, 5))
plt.plot(data['Close'], label='Close Price')
plt.title(f'{ticker} Stock Closing Price (2020-2024)')
plt.xlabel('Date')
plt.ylabel('Price (USD)')
plt.legend()
plt.tight_layout()
plt.savefig("closing_price.png")
plt.show()

# Moving Averages
data['MA50'] = data['Close'].rolling(50).mean()
data['MA200'] = data['Close'].rolling(200).mean()

# Plot Moving Averages
plt.figure(figsize=(12, 6))
plt.plot(data['Close'], label='Close Price', alpha=0.5)
plt.plot(data['MA50'], label='50-day MA', linestyle='--')
plt.plot(data['MA200'], label='200-day MA', linestyle='--')
plt.title(f'{ticker} Stock Price with Moving Averages')
plt.xlabel('Date')
plt.ylabel('Price (USD)')
plt.legend()
plt.tight_layout()
plt.savefig("moving_averages.png")
plt.show()
