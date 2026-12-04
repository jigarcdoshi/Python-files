import pandas as pd 
import numpy as np 


df = pd.read_csv("portfolio_returns.csv")
print(df)

df["ewma_04"] = df["daily_return"].ewm(
    alpha=0.4, adjust=False
).mean()

df["ewma_09"] = df["daily_return"].ewm(
    alpha=0.9, adjust=False
).mean()

print(df[["date", "daily_return", "ewma_04", "ewma_09"]])


# decay_factor = 0.94 

# df["squared_return"] = df["daily_return"] ** 2

# df["ewma_variance"] = df["squared_return"].ewm(
#     alpha = 1-decay_factor,
#     adjust = False
# ).mean() 

# df["ewma_volatility"] = np.sqrt(df["ewma_variance"])

# print(df)



def calculate_ewma(df, decay_factor=0.94): 

    df = df.copy()

    df = df.sort_values(by=["portfolio_id", "date"])
    
    df["squared_return"]  = df["daily_return"] ** 2 
    
    df["ewma_variance"] = (
        df.groupby("portfolio_id")["squared_return"]
        .transform(
            lambda x: x.ewm(
                alpha = 1-decay_factor, 
                adjust=False
            ).mean()
        )
    )

    df["ewma_volatility"] = np.sqrt(df["ewma_variance"])

    return df

result = calculate_ewma(df)
print(result)


import sqlite3
import pandas as pd

# Read our existing CSV
df = pd.read_csv("portfolio_returns.csv")

# Create a local SQLite database
conn = sqlite3.connect("risk_data.db")

# Save the DataFrame as a SQL table
df.to_sql(
    "portfolio_returns",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("Database created successfully")