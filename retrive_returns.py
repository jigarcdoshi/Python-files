import sqlite3
import pandas as pd 
import numpy as np 
def retrive_data(): 

    conn = sqlite3.connect("risk_data.db")
    try: 
        query = """
        SELECT * FROM portfolio_returns
        """
        df = pd.read_sql_query(query, conn)
        if df.empty:
            raise ValueError("no records found")
        return df 
    
    finally:
        conn.close()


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


def main(): 
    df = retrive_data()
    result = calculate_ewma(df)
    print(result)

if __name__ == "__main__":
    main()
    