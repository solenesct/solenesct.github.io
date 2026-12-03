import yfinance as yf


tickers = ["AMZN", "META", "MSFT", "GOOGL", "AAPL", "^IXIC"]

prix =yf.download(tickers, start="2020-01-01", auto_adjust=True, threads=True)["Close"]

print(prix.head())
print(prix.tail())
print(prix.shape)
print(prix.isna().sum())

prix.to_csv("prix_bourse.csv", index=True)
