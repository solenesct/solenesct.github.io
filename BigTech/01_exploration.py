import pandas as pd

#Charger le csv
df = pd.read_csv("layoffs.csv")

#Exploration des données 
print("--- Dimensions (lignes, colonnes) ---")
print(df.shape)

print("\n--- Colonnes ---")
pd.set_option("display.max_columns", None)
print(df.columns.tolist())

print("\n--- Types ---")
print(df.dtypes)

print("\n--- 5 premières lignes ---")
print(df.head())

print("\n--- Valeurs manquantes par colonne ---")
print(df.isna().sum())

# Vérification des dates

df["date"] = pd.to_datetime(df["date"], errors="coerce")
print("\n--- Période couverte ---")
print("Date min :", df["date"].min())
print("Date max :", df["date"].max())

# Vérifier l'orthographe des entreprises concernées 
print("\n--- Variantes de noms (Amazon, Meta, Google, Microsoft, Apple) ---")
motifs = "amazon|meta|facebook|google|alphabet|microsoft|apple"
noms = df[df["company"].str.contains(motifs, case=False, na=False)]["company"]
print(noms.value_counts())

#Trier et compter le nombre d'évènements par entreprise
df_big = df[df["company"].isin(["Amazon", "Google", "Microsoft", "Meta", "Apple"])]
print(df_big.groupby("company").size())


df_big = df_big.copy()   # évite un avertissement pandas au prochain changement
df_big["date"] = pd.to_datetime(df_big["date"], format="%m/%d/%Y")
print(df_big["total_laid_off"].isna().sum())

df_big = df_big.sort_values(["company", "date"])
df_big["ecart_jours"] = df_big.groupby("company")["date"].diff().dt.days
print(df_big[["company", "date", "ecart_jours"]])

proches = df_big[df_big["ecart_jours"] < 30]
print(proches[["company", "date", "ecart_jours"]])
print("Nombre d'annonces trop proches :", len(proches))

df_big["isole"] = df_big["ecart_jours"].isna() | (df_big["ecart_jours"] >= 30)
df_isoles = df_big[df_big["isole"]]
print(len(df_isoles))
print(df_isoles.groupby("company").size())

df_big.to_csv("layoffs_bigtech_all.csv", index=False)
df_isoles.to_csv("layoffs_bigtech_isoles.csv", index=False)