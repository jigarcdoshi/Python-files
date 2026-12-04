import numpy as np 

def calculate_var(returns, portfolio_value, confidence_level=0.99):
    if not( 250 <= len(returns) <= 1000):
        raise ValueError("Input size error") 
    
    returns = np.asarray(returns, dtype=np.float64)

    if returns.ndim != 1: 
        raise ValueError("Data is Not in proper format")

    if not np.all(np.isfinite(returns)): 
        raise ValueError("")
    if not np.isfinite(portfolio_value) or portfolio_value < 0: 
        raise ValueError("")
    if not np.isfinite(confidence_level) or not( 0 < confidence_level < 1): 
        raise ValueError("")

    losses = -portfolio_value * returns

    var = np.quantile(losses, confidence_level)

    return var

def main():
    rng  = np.random.default_rng(42)
    daily_returns = rng.normal(
        loc=0.0,
        scale=0.02,
        size=250
    )
    portfolio_value = 1_000_000

    result = calculate_var(
        daily_returns,
        portfolio_value
    )

    print(result)
    

if __name__ == "__main__": 
    main()