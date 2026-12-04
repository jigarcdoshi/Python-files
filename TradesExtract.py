import csv 
from pathlib import Path 
from decimal import Decimal, InvalidOperation
from collections import defaultdict


def read_file(file_path):
    with file_path.open("r", encoding="utf-8", newline="") as file:
        yield from csv.DictReader(file)

def validate_trade(trade):
    try:
        return {
            "trade_id": trade["trade_id"],
            "portfolio_id": trade["portfolio_id"],
            "amount": Decimal(trade["amount"])
        }

    except (InvalidOperation, KeyError, TypeError):
        print(f"Skipping invalid trade: {trade}")

def calculate_exposure(trades):
    seen = set()
    exposure = defaultdict(Decimal)
    for trade in trades:
        valid_trade = validate_trade(trade)
        if not valid_trade:
            continue
        if valid_trade["trade_id"] in seen:
            continue
        else:
            exposure[valid_trade["portfolio_id"]] += valid_trade["amount"]
            seen.add(valid_trade["trade_id"])

    return exposure



def main():
    file_path = Path(__file__).resolve().parent / "trades1.csv"
    trades = read_file(file_path)
    return calculate_exposure(trades)

if __name__ == "__main__":
    print(dict(main()))



import csv
import sqlite3
from decimal import Decimal
from collections import defaultdict


def calculate_exposure2(file_path):
    totals = defaultdict(Decimal)

    with sqlite3.connect("trade_ids.db") as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS seen_trades (
                trade_id TEXT PRIMARY KEY
            )
        """)

        with open(file_path, newline="") as file:
            reader = csv.DictReader(file)

            for trade in reader:
                trade_id = trade["trade_id"]

                cursor = conn.execute(
                    """
                    INSERT OR IGNORE INTO seen_trades (trade_id)
                    VALUES (?)
                    """,
                    (trade_id,)
                )

                if cursor.rowcount == 0:
                    continue

                totals[trade["portfolio_id"]] += Decimal(
                    trade["amount"]
                )

        conn.commit()

    return dict(totals)

import pandas as pd

df = pd.DataFrame({
    "trade_id": ["T1", "T2", "T3", "T1", "T4"],
    "portfolio_id": ["P1", "P2", "P1", "P1", "P2"],
    "amount": [100, 200, 150, 100, 50]
})

print(df)