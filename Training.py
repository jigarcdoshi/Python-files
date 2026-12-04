# securities = [
#     {"id": 101, "symbol": "AAPL", "sector": "Tech"},
#     {"id": 102, "symbol": "MSFT", "sector": "Tech"},
#     {"id": 103, "symbol": "JPM", "sector": "Finance"},
# ]

# trades = [
#     {"trade_id": 1, "security_id": 101, "qty": 50, "price": 200},
#     {"trade_id": 2, "security_id": 102, "qty": 30, "price": 400},
#     {"trade_id": 3, "security_id": 101, "qty": 20, "price": 210},
#     {"trade_id": 4, "security_id": 103, "qty": 10, "price": 180},
# ]
  

# security_map = {
#     s["id"]: s for s in securities
# }

# trades_map = {
#     t["trade_id"]: t for t in trades
# }

# valid_trades = []

# for t in trades:
#     security = security_map.get(t["security_id"], None )
#     if security:
#         symbol = security["symbol"]
#         sector = security["sector"]
        
#         valid_trade = {
#             **t, 
#             "symbol": symbol,
#             "sector": sector,
#             "notional": t["qty"] * t["price"]
            
#         }

#         valid_trades.append(valid_trade)
        
#         print(valid_trade)

# sector_map = {}
# for vt in valid_trades:
#     sector = vt["sector"]
#     sector_map[sector] = sector_map.get(sector, 0) +  vt["notional"]

# print(sector_map)


# securities = [
#     {"id": 101, "symbol": "AAPL", "sector": "Tech"},
#     {"id": 102, "symbol": "MSFT", "sector": "Tech"},
#     {"id": 103, "symbol": "JPM", "sector": "Finance"},
# ]

# trades = [
#     {"id": 1, "security_id": 101, "qty": 50, "price": 200},
#     {"id": 2, "security_id": 102, "qty": 30, "price": 400},
#     {"id": 3, "security_id": 101, "qty": -20, "price": 210},
#     {"id": 4, "security_id": 103, "qty": 10, "price": 180},
#     {"id": 5, "security_id": 999, "qty": 15, "price": 100},
# ]

# security_map = { 
#     s["id"] : s for s in securities
# }

# valid_trades = [] 
# for t in trades: 
#     if t["security_id"] in security_map: 
#         valid_trades.append(t)

# for vt in valid_trades: 
#     id = vt["security_id"]
#     symbol = security_map[id]["symbol"]
#     sector = security_map[id]["sector"]

#     vt["symbol"] = symbol 
#     vt["sector"] = sector

#     vt["notional"] = vt["qty"] * vt["price"]

# from collections import defaultdict
# from decimal import Decimal

# sector_map = defaultdict(int)
# for vt in valid_trades:
#     sector_map[vt["sector"]] += vt["notional"]

# print(dict(sector_map)) 

import csv 
from pathlib import Path
from collections import defaultdict
import json 

csv_path = Path(__file__).resolve().parent/"trades2.csv"
json_path = Path(__file__).resolve().parent/"securities.json"

def calculate_notional(csv_path, json_path):
    securities = {} 
    valid_trades = []
    total_dict = defaultdict(int)
    try:
        with json_path.open("r", encoding="utf-8") as json_file: 
            data = json.load(json_file)
            #  data is a list 
            securities= {
                s["id"]: s for s in data
            }
        print(securities)


        with csv_path.open("r", encoding="utf-8") as file:
            trades = csv.DictReader(file)
            
            for t in trades:
                if int(t["security_id"]) not in securities:
                    continue
                security_id = int(t["security_id"])

                enriched_trade = { 
                    **t, 
                    "symbol": securities[security_id]["symbol"],
                    "notional": int(t["qty"]) * int(t["price"])
                }
                valid_trades.append(enriched_trade)

                total_dict[enriched_trade["symbol"]] += enriched_trade["notional"] 
                
            print( valid_trades)
            print(total_dict)
            return valid_trades, dict(total_dict)

    except (FileNotFoundError) as exec:
        print(exec)






print( calculate_notional(csv_path, json_path)) 



import pandas as pd

securities_df = pd.DataFrame([
    {"id": 101, "symbol": "AAPL", "sector": "Tech"},
    {"id": 102, "symbol": "MSFT", "sector": "Tech"},
    {"id": 103, "symbol": "JPM", "sector": "Finance"},
])

trades_df = pd.DataFrame([
    {"trade_id": 1, "security_id": 101, "qty": 50, "price": 200},
    {"trade_id": 2, "security_id": 102, "qty": 30, "price": 400},
    {"trade_id": 3, "security_id": 101, "qty": -20, "price": 210},
    {"trade_id": 4, "security_id": 103, "qty": 10, "price": 180},
    {"trade_id": 5, "security_id": 999, "qty": 15, "price": 100},
])

def process_trades_pandas(securities_df, trades_df):
    # Join the trades with securities using security_id and id. 
    joined_df = trades_df.merge(
        securities_df,
        left_on="security_id", 
        right_on="id",
        how="inner"
    )
    joined_df["notional"] = joined_df["qty"] * joined_df["price"]

    aggregate_df = joined_df.groupby("sector")["notional"].sum()

    print(joined_df)

    return joined_df, aggregate_df.to_dict()

print( process_trades_pandas(securities_df, trades_df) )



positions_df = pd.DataFrame([
    {"account": "A1", "security_id": 101, "quantity": 100},
    {"account": "A1", "security_id": 102, "quantity": -50},
    {"account": "A2", "security_id": 101, "quantity": 200},
    {"account": "A2", "security_id": 103, "quantity": 75},
    {"account": "A3", "security_id": 999, "quantity": 40},
])

securities_df = pd.DataFrame([
    {"id": 101, "symbol": "AAPL", "price": 200},
    {"id": 102, "symbol": "MSFT", "price": 400},
    {"id": 103, "symbol": "JPM", "price": 180},
])


def calculate_account_exposure(positions_df, securities_df):

    joined_df = positions_df.merge(
        securities_df, 
        left_on="security_id",
        right_on="id",
        how="inner"
    )

    joined_df["market_value"] = joined_df["quantity"] * joined_df["price"]

    aggregate_df = joined_df.groupby("account")["market_value"].sum()

    return joined_df, aggregate_df.to_dict()


print( calculate_account_exposure(positions_df, securities_df) )

'''
Task	Pandas pattern
Load CSV	pd.read_csv("trades.csv")
Load JSON	pd.read_json("securities.json")
Join tables	df.merge(other, left_on="a", right_on="b")
Filter rows	df[df["qty"] > 0]
Select columns	df[["symbol", "qty"]]
Create column	df["notional"] = df["qty"] * df["price"]
Map lookup	df["symbol"] = df["id"].map(symbol_map)
Group and sum	df.groupby("symbol")["notional"].sum()
Aggregate multiple metrics	df.groupby("symbol").agg(...)
Group-level column	df.groupby("symbol")["qty"].transform("sum")
Remove duplicates	df.drop_duplicates(subset=["trade_id"])
Sort rows	df.sort_values("notional", ascending=False)
Handle missing values	df.dropna(subset=["symbol"])
Convert to records	df.to_dict("records")

'''


import pandas as pd
import numpy as np

trades_df = pd.DataFrame([
    {"trade_id": 1, "symbol": "AAPL", "qty": 50, "price": 200, "status": "EXECUTED"},
    {"trade_id": 2, "symbol": "MSFT", "qty": -30, "price": 400, "status": "EXECUTED"},
    {"trade_id": 3, "symbol": "AAPL", "qty": -20, "price": 210, "status": "CANCELLED"},
    {"trade_id": 4, "symbol": "JPM", "qty": 10, "price": 180, "status": "EXECUTED"},
    {"trade_id": 5, "symbol": "MSFT", "qty": 15, "price": 410, "status": "PENDING"},
    {"trade_id": 6, "symbol": "AAPL", "qty": -10, "price": 205, "status": "EXECUTED"},
])

def analyze_executed_trades(trades_df):
    filtered_trades = trades_df[trades_df["status"] == "EXECUTED"].copy()
    filtered_trades["side"] = np.where(filtered_trades["qty"] > 0, "BUY", "SELL")
    filtered_trades["notional"] = filtered_trades["qty"] * filtered_trades["price"]
    filtered_trades["abs_notional"] = filtered_trades["notional"].abs()
    filtered_trades = filtered_trades.sort_values("abs_notional", ascending=False)

    agg_df = filtered_trades.groupby("symbol")["abs_notional"].sum()


    return filtered_trades, agg_df.to_dict()

print( analyze_executed_trades(trades_df) )


accounts = ["A1", "A1", "A2", "A2", "A1"]
dates1 = [
    "2026-01-01",
    "2026-01-03",
    "2026-01-01",
    "2026-01-04",
    "2026-01-04"
]

dates2 = [
    "2026-01-02",
    "2026-01-03",
    "2026-01-01",
    "2026-01-05",
    "2026-01-06"
]

amounts1 = [100, 300, 200, 500, 400]
amounts2 = [100+100, 300+100, 200+50, 500+75, 400+200]


def build_account_dataframe(accounts, dates, amounts):
    df = pd.DataFrame({
        "accounts": accounts, 
        "dates" : pd.to_datetime(dates),
        "amounts": amounts
    }).sort_values(by=["accounts", "dates"], ascending=True).reset_index(drop=True)

    print(df)
    return(df)
    

# build_account_dataframe(accounts, dates, amounts)

accounts = ["B2", "A1", "B2", "A1"]
dates = [
    "2026-02-05",
    "2026-02-03",
    "2026-02-01",
    "2026-02-01"
]
balances = [800, 300, 400, 100]

def prepare_balances(accounts, dates, balances):
    df = pd.DataFrame({
        "account": accounts, 
        "date": pd.to_datetime(dates),
        "balance": balances, 
    }).sort_values(by=["account", "date"]).reset_index(drop=True)

    print(df)

import pandas as pd

dates = [
    "2026-01-01",
    "2026-01-03",
    "2026-01-04",
    "2026-01-07",
]
balances = [100, 300, 400, 700]

def calculate_rolling_average(dates, balances):

    avg_df = pd.DataFrame({
        "dates": pd.to_datetime(dates),
        "balances": balances
    })
    avg_df["rolling_avg"] = avg_df.sort_values(by="dates", ascending=True).rolling("3D", on="dates")["balances"].mean()

    return avg_df
print( calculate_rolling_average(dates, balances) )


accounts = ["A1", "A2", "A1", "A2", "A1", "A2"]
dates = [
    "2026-01-01",
    "2026-01-01",
    "2026-01-03",
    "2026-01-03",
    "2026-01-04",
    "2026-01-05"
]
balances = [100, 200, 300, 600, 400, 1000]

def calculate_account_rolling_avg(accounts, dates, balances):

    df = pd.DataFrame({
        "account": accounts, 
        "date": pd.to_datetime(dates),
        "balance": balances
    }).sort_values(by=["account", "date"]).reset_index(drop="True")

    temp_df = df.groupby("account")["balance"].sum().copy()
    print( temp_df )

    df["rolliing_avg"] = (df.groupby("account").rolling("3D", on="date")["balance"].mean()).to_numpy()
    
    print(df)

print(calculate_account_rolling_avg(accounts, dates, balances))


accounts = ["A1", "A2"]

dates1 = ["2026-01-01", "2026-01-03", "2026-01-04"]
amount1 = [100, 300, 400]

dates2 = ["2026-01-01", "2026-01-03", "2026-01-05"]
amount2 = [200, 600, 1000]
def calculate_rolling_avg2(accounts, dates1, dates2, amount1, amount2):
    df = pd.concat([
        pd.DataFrame({
            "account": accounts[0],
            "date": pd.to_datetime(dates1),
            "amount": amount1
        }),
        pd.DataFrame({
            "account": accounts[1],
            "date": pd.to_datetime(dates2),
            "amount": amount2
        })
    ], ignore_index=True)

    df = df.sort_values(by=["account", "date"])
    df["rolling_avg"] = (df.groupby("account").rolling("3D", on="date")["amount"].mean()).to_numpy()

    print(df)

    return 

calculate_rolling_avg2(accounts, dates1, dates2, amount1, amount2)


trades = [
    {
        "trade_id": 1,
        "security": {"symbol": "AAPL", "sector": "Tech"},
        "execution": {"qty": 50, "price": 200}
    },
    {
        "trade_id": 2,
        "security": {"symbol": "MSFT", "sector": "Tech"},
        "execution": {"qty": -20, "price": 400}
    },
    {
        "trade_id": 3,
        "security": {"symbol": "JPM", "sector": "Finance"},
        "execution": {"qty": 10, "price": 180}
    },
    {
        "trade_id": 4,
        "security": {"symbol": "AAPL", "sector": "Tech"},
        "execution": {"qty": 15, "price": 210}
    }
] 


def calculate_trades(trades): 
    flatten_trades = []

    for trade in trades: 
        flatten_trade = {
            "trade_id": trade["trade_id"],
            "symbol": trade["security"]["symbol"],
            "sector": trade["security"]["sector"],
            "qty": trade["execution"]["qty"],
            "price": trade["execution"]["price"]
        }
        flatten_trades.append(flatten_trade)

    flatten_trades2 = [
        {
            "trade_id" : t["trade_id"],
            **t["security"],
            **t["execution"] 
        } 
        for t in trades
    ]
    
    print(flatten_trades2)    

    print(flatten_trades)

 

print(calculate_trades(trades))


internal_trades = [
    {"trade_id": 101, "symbol": "AAPL", "qty": 50, "price": 200},
    {"trade_id": 102, "symbol": "MSFT", "qty": 30, "price": 400},
    {"trade_id": 103, "symbol": "JPM", "qty": 20, "price": 180},
    {"trade_id": 104, "symbol": "AAPL", "qty": 10, "price": 210}
]

external_trades = [
    {"trade_id": 101, "symbol": "AAPL", "qty": 50, "price": 200},
    {"trade_id": 102, "symbol": "MSFT", "qty": 25, "price": 400},
    {"trade_id": 103, "symbol": "JPM", "qty": 20, "price": 181},
    {"trade_id": 105, "symbol": "TSLA", "qty": 15, "price": 250}
]

def reconcile_trades(internal_trades, external_trades):
    it_dict = { 
        it["trade_id"]: it for it in internal_trades
    }

    et_dict = { 
        et["trade_id"]: et for et in external_trades
    }

    matched = []
    mismatched= []
    internal_only = [] 
    external_only = []

    for key, value in it_dict.items():
        if key not in et_dict: 
            internal_only.append( value )
            continue 
        differences = {} 
        if key in external_trades:
            for field in ["symbol", "qty", "value"]: 
                et_value = et_dict[key]
                if value[field] != et_value[field]: 
                    differences[field] = { 
                        "internal": value[field],
                        "external": et_value[field]
                    }
        if len(differences):
            mismatched.append({
                "trade_id": key, 
                "differences": differences
            })
            continue
        matched.append(value)

    for key, value in et_dict.items(): 
        if key not in it_dict: 
            external_only.append(value)

    return {
        "matched": matched, 
        "mismatched": mismatched, 
        "internal_only": internal_only, 
        "external_only": external_only
    }




trades = [
    {"trade_id": 101, "account": "A1", "symbol": "AAPL", "qty": 50},
    {"trade_id": 102, "account": "A2", "symbol": "MSFT", "qty": 30},
    {"trade_id": 103, "account": "A1", "symbol": "AAPL", "qty": -20},
    {"trade_id": 104, "account": "A1", "symbol": "JPM", "qty": 10},
    {"trade_id": 105, "account": "A2", "symbol": "MSFT", "qty": -10},
    {"trade_id": 103, "account": "A1", "symbol": "AAPL", "qty": -20},
    {"trade_id": 106, "account": "A3", "symbol": "AAPL", "qty": 15}
]

from collections import Counter
def summarize_trades(trades):
    net_qty_by_account = defaultdict(int)
    trade_set = set() 
    unique_accounts = set() 
    trade_count_by_symbol = Counter()

    for t in trades: 
        trade_id = t["trade_id"]
        if trade_id in trade_set: 
            continue
       
        trade_set.add(trade_id)
        
        account = t["account"]
        qty = t["qty"]
        net_qty_by_account[account] += qty

        symbol = t["symbol"]
        trade_count_by_symbol[symbol] += 1

        unique_accounts.add(account)


    return {
        "net_qty_by_account": dict(net_qty_by_account), 
        "trade_count_by_symbol": dict(trade_count_by_symbol),
        "unique_accounts": unique_accounts
    } 

print( summarize_trades(trades))





import asyncio

async def fetch_trades(source):
    await asyncio.sleep(2)
    print(f"{source}_trade_1, {source}_trade_2")
    return 

async def main(): 
    result = await asyncio.gather(
        fetch_trades("NYSE"),
        fetch_trades("NASDAQ"),
        fetch_trades("CBQE")
    )

    return result 

if __name__ == "__main__":
    asyncio.run(main())
