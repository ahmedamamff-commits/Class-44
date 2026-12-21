import pandas as pd
import numpy as np
print("="*60)
print("   RETAIL STORE TRANSACTION LOG: 60 TRANSACTIONS")
print("="*60)

#DATASET
#4 stores, 5 categories of transactions
stores = ["Store A", "Store B", "Store C", "Store D"]
categories = ["Electronics", "Clothing", "Groceries", "Furniture", "Toys"]
data = {
    "Store": np.random.choice(stores, 4, 60),
    "Category": np.random.choice(categories, 5, 60),
    "Amount": np.random.randint(60)
}

df = pd.DataFrame(data)

#STEP 1: CALCULATED COLUMNS
print("\nSTEP 1: Computing total and average transaction amounts and assigning them to their respective stores...")
df["Total"] = df[["Store", "Category", "Amount"]].sum(axis=1)
df["Average"] = df["Total"] / 5

#FULL REPORT
print("\nFULL TRANSACTION REPORT")
print("-"*60)
display_cols = ["Store", "Category", "Amount", "Total", "Average"]
pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 10)
print(df[display_cols].to_string(index=False))


#STEP 5: SORT BY AVERAGE
top5 = df.sort_values("Average", ascending=False).head(5)
print("\nTOP TRANSACTIONS (by Average)")
print("-" * 45)
print(top5[["Store", "Category", "Amount", "Total", "Average"]].to_string(index=False))

