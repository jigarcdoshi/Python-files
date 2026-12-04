import csv 
from pathlib import Path 
from collections import defaultdict
from decimal import Decimal
# with trades_path.open("r", encoding="utf-8") as file: 
#     data = file.read()
#     print(data)

# with trades_path.open("r", encoding="utf-8") as file: 
#     for line in file:
#         words = line.split(",")
#         print(words)     

'''
Task: Read the file, remove duplicate trade_id values 
(keeping the first occurrence), and calculate total amount per portfolio.
'''

trades_path = Path(__file__).resolve().parent / "trades1.csv"
print(trades_path)

def calculate_portfolio_exposure(file_path):
    totalvalue = defaultdict(Decimal)
    seen = set()
    try:
        with file_path.open("r", encoding="utf-8", newline = "") as file:
            trades = csv.DictReader(file)

            for trade in trades:
                trade_id =  trade["trade_id"]
                if trade_id in seen:
                    continue

                portfolio_id = trade["portfolio_id"]
                amount = Decimal(trade["amount"])                
                
                totalvalue[portfolio_id] += amount
                seen.add(trade_id) 

        print(dict(totalvalue))

    except (FileNotFoundError) as excep:
        print(excep)


calculate_portfolio_exposure(trades_path)

import pandas as pd

df = pd.read_csv("trades1.csv")

print(df.head())
print(df.columns)
print(df.shape)
print(df.dtypes)
df = df.drop_duplicates(
    subset=["trade_id"],
    keep="first"
)

print(df["amount"])

result = df.groupby("portfolio_id")["amount"].sum()
print(result.to_dict())



print(df["amount"])
print(df[["trade_id", "portfolio_id"]])
print(df["amount"].sum())

print(df[ df["amount"] > 200] )
print(df[ df["portfolio_id"] == "P1"])
print(df[ (df["portfolio_id"] == "P1" ) & (df["amount"] > 200)  ])


print(df.sort_values(by="amount", ascending=False))

print(df.sort_values(by=["portfolio_id","amount"], ascending=[True, False]))

print(df[ df["amount"] > 150 ].sort_values(by="amount", ascending=False))

from concurrent.futures import ThreadPoolExecutor
import time

def fetch_data(task_id):
    time.sleep(1)  # Simulates I/O waiting
    return f"Task {task_id} completed"

with ThreadPoolExecutor(max_workers=5) as executor:
    results = list(executor.map(fetch_data, range(5)))

print(results)

