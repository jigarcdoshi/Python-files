from collections import defaultdict

Day_1_start =  ["AAPL 100", "GOOG 200", "CASH 10"]
Day_1_transactions = ["AAPL SL 50 30000", "GOOG BY 10 10000"]
Day1_Position = ["AAPL 50", "GOOG 220", "CASH 20000"]

d = defaultdict(int)
for record in Day_1_start:
    stock, qty = record.split(" ")
    d[stock] += int(qty)
    print(stock, qty)

for tx in Day_1_transactions:
    stock, side, qty, notional = tx.split(" ")
    sign = -1 if side == "BY" else 1 
    d["CASH"] = d["CASH"] + (sign)* (int(notional))
    d[stock] = d[stock] + (-1)*(sign)*(int(qty))
        
    # if side == "BY":
    #     d["CASH"] -= int(notional)
    #     d[stock] += int(qty)
    # else: 
    #     d["CASH"] += int(notional)
    #     d[stock] -= int(qty)

print("-------------------------")
print(d)
print("-------------------------")


output = [] 
for pos in Day1_Position: 
    stock, qty = pos.split(" ")
    if stock in d:
        if d[stock] != int(qty):
            delta = int(qty) - d[stock]
            output.append((" ").join([stock, str(delta)]))


print("-------------------------")
print(output)
print("-------------------------")
    

    