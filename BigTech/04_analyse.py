import duckdb
import pandas as pd

con = duckdb.connect("bigtech.db")
query = open("queries_analyse.sql", "r").read()
result = con.execute(query).df()

# Vérification des données
print(result[["ticker", "date_annonce"]].head())
print(result.shape)
print(result.columns.tolist())
print(result.dtypes)

# Vérification des anomalies liées aux weekends 
print((result["ticker"] == "AMZN").sum())
print((result["jour_0"] != result["date_annonce"]).sum())
print(((result["ticker"] == "AMZN") & (result["jour_0"] != result["date_annonce"])).sum())
print(result[result["ticker"] == "AMZN"])
print(result[result["jour_0"] != result["date_annonce"]])
print(result[(result["ticker"] == "AMZN") & (result["jour_0"] != result["date_annonce"])])

# Création de la nouvelle colonne "jour_semaine" pour vérifier les jours de la semaine des annonces
result["jour_semaine"] = result["date_annonce"].dt.day_name()
print(result[["ticker", "date_annonce", "jour_semaine"]].head())
print(result["jour_semaine"].value_counts())

# Rendements 
pd.set_option("display.max_columns", None)

print(result["cloture_j5"].isna().sum())
print(result["cloture_j30"].isna().sum())

result["rend_j1"] = result["cloture_j1"] / result["cloture_ref"] - 1
result["rend_j5"] = result["cloture_j5"] / result["cloture_ref"] - 1
result["rend_j30"] = result["cloture_j30"] / result["cloture_ref"] - 1

print(result[["ticker", "date_annonce", "rend_j1", "rend_j5", "rend_j30"]].head())
print(result[["rend_j1", "rend_j5", "rend_j30"]].mean())

con.close()