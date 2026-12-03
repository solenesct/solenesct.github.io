import pandas as pd 
import duckdb

prix = pd.read_csv("prix_bourse.csv", index_col="Date", parse_dates=True)
prix_long = prix.reset_index().melt(id_vars="Date", var_name = "ticker", value_name = "cloture")

print(prix_long.head())
print(prix_long.shape)

df_events = pd.read_csv("layoffs_bigtech_all.csv")
df_events["date"] = pd.to_datetime(df_events["date"])

tickers_map = {
    "Amazon": "AMZN",
    "Meta": "META",
    "Microsoft": "MSFT",
    "Google": "GOOGL",
    "Apple": "AAPL"
}

df_events["ticker"] = df_events["company"].map(tickers_map)

print(df_events[["company", "ticker", "date"]].head())
print("Tickers manquants :", df_events["ticker"].isna().sum())
print(df_events.dtypes["date"])

con = duckdb.connect("bigtech.db")
con.execute("CREATE OR REPLACE TABLE prix AS SELECT * FROM prix_long")
con.execute("CREATE OR REPLACE TABLE evenements AS SELECT * FROM df_events")

print(con.execute("SELECT ticker, COUNT(*) FROM prix GROUP BY ticker").df())
print(con.execute("SELECT ticker, COUNT(*) FROM evenements GROUP BY ticker").df())