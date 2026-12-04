

# '''
#     "Calculate the total value of settled trades for each stock symbol."
# '''
# import csv 
# from pathlib import Path
# from collections import defaultdict

# trades_path = Path(__file__).resolve().parent / "trades.csv"
# with trades_path.open("r", encoding="utf-8", newline="") as trades_file: 
#     reader = csv.DictReader(trades_file)
#     symbol_value = defaultdict(int)
#     for row in reader:
#         if row['status'] == "SETTLED":
#             symbol = row['symbol'] 
#             symbol_value[symbol] += (float(row['quantity']) * float(row['price']))

# for key, value in symbol_value.items():
#     print(f'Symbol = {key} TotalValue = {value}' )


from pathlib import Path 
import csv
from decimal import Decimal, InvalidOperation 
import sys
from collections import defaultdict


trades_path = Path(__file__).resolve().parent / "trades.csv"
try:
    with trades_path.open("r", encoding="utf-8", newline="") as trades_file: 
        reader = csv.DictReader(trades_file)
        required_columns = {"trade_id", "symbol", "quantity", "price", "status"}

        if reader.fieldnames is None:
            raise ValueError("No required columns exsits")
        missing_columns = required_columns - set(reader.fieldnames)
        if missing_columns:
            raise ValueError(f"Following columns are missing {(',').join(missing_columns)}")

        symbol_value = defaultdict(int)
        for record_number, row in enumerate(reader, start=2): 
            if(row['status'].strip() != "SETTLED"):
                continue
            try:
                quantity = Decimal(row["quantity"].strip())
                price = Decimal(row["price"].strip())
                symbol = row["symbol"].strip()

            except(ValueError) as exec:
                raise(ValueError(
                    f'Incorrect value from csv at record_number: {record_number}' 
                )) from exec

            symbol_value[symbol] += (quantity * price)
            

except (FileNotFoundError, 
        PermissionError, 
        UnicodeDecodeError, 
        csv.KeyError,
        csv.ValueError, 
        ValueError) as exc:
    raise SystemExit(1) from exc


for symbol, total in symbol_value.items(): 
    print(f'Symbol = {symbol} TotalValue: {total}')


trades = [
    {"id": 1, "symbol": "AAPL", "amount": 100, "status": "SETTLED"},
    {"id": 2, "symbol": "MSFT", "amount": 200, "status": "PENDING"},
    {"id": 3, "symbol": "AAPL", "amount": 300, "status": "SETTLED"},
    {"id": 4, "symbol": "GOOG", "amount": 150, "status": "SETTLED"},
    {"id": 5, "symbol": "MSFT", "amount": 250, "status": "SETTLED"}
] 

'''
Your task: Write a function calculate_settled_totals(trades) that:
1. Filters records where status == "SETTLED".
2. Groups records by symbol.
3. Calculates the sum of amount for each symbol.
4. Returns a dictionary.

Expected output:
{
    "AAPL": 400,
    "GOOG": 150,
    "MSFT": 250
}
'''

def calculate_settled_totals1(trades):
    settled_values = defaultdict(float)

    for trade in trades:
        if trade["status"] == "SETTLED":
            symbol = trade['symbol']
            settled_values[symbol] += trade["amount"]

    for symbol, amount in settled_values.items():
        print(f'{symbol} : {amount}')

    return settled_values



calculate_settled_totals1(trades)


trades = [    
    {"id": 101, "symbol": "AAPL", "amount": 100, "status": "SETTLED"},    
    {"id": 102, "symbol": "MSFT", "amount": 200, "status": "SETTLED"},    
    {"id": 101, "symbol": "AAPL", "amount": 100, "status": "SETTLED"},    
    {"id": 103, "symbol": "AAPL", "amount": 300, "status": "SETTLED"},    
    {"id": 104, "symbol": "GOOG", "amount": 150, "status": "PENDING"}
]


'''
Requirements
1. Process only settled trades.
2. Count each unique trade ID only once.
3. Group totals by symbol.
4. Return a dictionary.
5. Assume duplicate IDs have identical records; retain the first settled occurrence.
'''

from collections import defaultdict

def calculate_settled_totals(trades):
    # Your solution
    settled_values = defaultdict(Decimal)
    seen = set()
    for trade in trades:
        if trade["id"] in seen or trade["status"] !="SETTLED":
            continue
        settled_values[trade["symbol"]] += Decimal(trade["amount"])
        seen.add(trade["id"])

    for symbol, amount in settled_values.items():
        print(f'{symbol} : {amount}' )

    return dict(settled_values)


'''
Second approach JSON files
'''

from pathlib import Path
import json

def aggregate_successful_transactions(file_path):

    file_path = Path(__file__).resolve().parent / "accounts.json"
    succeful_transactions = defaultdict(Decimal)

    with Path(file_path).open( "r", encoding="utf-8", newline="") as file:
        data = json.load(file)
        for account in data["accounts"]: 
            for transaction in account["transactions"]:
                if transaction["status"] == "SUCCESS":
                    succeful_transactions[account["account_id"]] += Decimal(transaction["amount"])

    return dict(succeful_transactions)

print( aggregate_successful_transactions("accounts.json") )


import json
from pathlib import Path
from decimal import Decimal, InvalidOperation
from collections import defaultdict


def aggregate_successful_transactions2(file_path):

    output_transactions = defaultdict(Decimal)
    invalid_transacids = []
    with Path(file_path).open("r", encoding="utf-8", newline="") as file: 
        data = json.load(file)
        for account in data["accounts"]:
            for transaction in account["transactions"]: 
                if transaction["status"] != "SUCCESS":
                    continue
                try:
                    output_transactions[account["account_id"]] += Decimal(transaction["amount"]) 
                except (InvalidOperation, KeyError) as exec:
                    invalid_transacids.append(transaction["transaction_id"])

    # print(output_transactions)
    return dict(output_transactions), invalid_transacids

# print(aggregate_successful_transactions2("accounts.json"))



def twoSum(nums, target):

    d = defaultdict(int)

    for index, val in enumerate(nums): 
        # print(index)
        # print(val)
        if (target-val) in d:
            return [ d[target-val], index]
        d[val] = index

    return []
        
print( twoSum([3,2,4], 6))

nums = [4, 6, 8]
start = 0
end = 10

# Output:
# ["0-3", "5", "7", "9-10"]

def missingNumberRange(nums, start, end): 
    temp_nums = [start - 1] + nums + [end + 1]
    result = []
    i = 0
    for j in range(1, len(temp_nums)):
        diff = temp_nums[j] - temp_nums[i]
        if(diff) > 2:
            result.append(str(temp_nums[i] + 1) + "-" + str(temp_nums[j] - 1))
        elif (diff == 2):
            result.append(str(temp_nums[i] + 1))
        i+=1    

    return result

print(missingNumberRange(nums, start, end))


def containsDuplicate(nums):
    d = {}
    for i in nums:
        if i in d:
            return True
        d[i] = 0 
    return False

def isAnagram(s, t):
    d = defaultdict(int)
    for c in s:
        d[c] += 1
    for c in t:
        if c not in d:
            return False 
        d[c] -= 1
        if d[c] == 0:
            del d[c]

    return False if len(d) else True 
'''
Input:
["eat", "tea", "tan", "ate", "nat", "bat"]

Output:
[
    ["eat", "tea", "ate"],
    ["tan", "nat"],
    ["bat"]
]
'''
input = ["eat", "tea", "tan", "ate", "nat", "bat"]

def groupAnagrams(input): 
    d = {} 

    def createkey(word):
        count = [0] * 26
        for c in word: 
            index = ord(c)- ord('a')
            count[index]+=1 

        return tuple(count)

    for word in input:
        key = createkey(word)
        if key in d:
            d[key].append(word)
        else:
            d[key] = [word]

    return list(d.values())

prices = [7,1,5,3,6,4]
def maxProfit(prices):
    if not prices:
        return 0
    
    profitSoFar = 0 
    cost = prices[0]
    for price in prices[1:]:
        profitSoFar = max(profitSoFar, (price-cost))
        if price < cost:
            cost = price

    return profitSoFar

print(maxProfit(prices))


def productExceptSelf(nums): 
    result = [1]*len(nums)

    for i in range(1, len(nums)):
        result[i] = nums[i-1] * result[i-1]

    rightproduct = 1
    for i in range(len(result)-1, -1, -1):
        result[i] = result[i] * rightproduct
        rightproduct = nums[i] * rightproduct
        
    print(result)
    return result


print(productExceptSelf([1,2,3,4]))

class A:
    def show(self):
        print("A")


class B(A):
    def show(self):
        print("B")
        super().show()


class C(A):
    def show(self):
        print("C")
        super().show()


class D(B, C):
    pass

B().show()
D().show()

print([cls.__name__ for cls in D.__mro__])

from contextlib import contextmanager

@contextmanager
def my_file(filename):
    print("Opening file")
    f = open(filename, "a")

    try:
        yield f
    finally:
        print("Closing file")
        f.close()


# cm = my_file("accounts.json")
# with cm as f:
#     f.write("Hello World")
#     f.write("Hello1 ")
#     f.write("hello2 ")


    from contextlib import contextmanager

@contextmanager
def demo():
    print("Before yield")

    try:
        yield "Hello"
    except ZeroDivisionError:
        print("YOu are trying to divide by zero")
    
    finally:
        print("After yield")
    
with demo() as value:
    print(value)
    print(10 / 0)

from contextlib import contextmanager

@contextmanager
def ignore_errors():
    try:
        yield
    except Exception as e:
        print("ValueError handled", e)

with ignore_errors():
    print("Before")
    raise ValueError("Something went wrong")
   
print("After")

from contextlib import contextmanager
import time

@contextmanager
def timer():
    start = time.perf_counter()

    try:
        yield
    finally:
        elapsed = time.perf_counter() - start
        print(f"Elapsed: {elapsed:.4f} seconds")

with timer():
    total = sum(range(1_000_000))


    from contextlib import nullcontext

def read_data(source):
    if isinstance(source, str):
        context = open(source, "r")
    else:
        context = nullcontext(source)

    with context as f:
        return f.read()


def counter():
    print("Starting")
    yield 1

    print("Resuming")
    yield 2

    print("Finished")


gen = counter()

print(next(gen))
print(next(gen))
try:
    print(next(gen))
except StopIteration:
    print("Done")


class MyCounter:
    def __init__(self, limit):
        self.limit = limit
        self.current = 0 
    
    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.limit:
            raise StopIteration

        self.current += 1 
        return self.current

counter = MyCounter(5)

for n in counter:
    print(n)