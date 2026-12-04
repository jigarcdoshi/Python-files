from abc import ABC, abstractmethod
from enum import Enum
from dataclasses import dataclass

class Side(Enum):
    BUY = "BUY"
    SELL = "SELL"


class Trade:
    def __init__(
        self,
        trade_id: str,
        trader_id: str,
        symbol: str,
        side: Side,
        quantity: int,
        price: float,
        timestamp: int,
    ):
        self.trade_id = trade_id
        self.trader_id = trader_id
        self.symbol = symbol
        self.side = side
        self.quantity = quantity
        self.price = price
        self.timestamp = timestamp

    @property
    def quantity(self) -> int:
        return self._quantity

    @quantity.setter
    def quantity(self, value: int) -> None:
        if value <= 0:
            raise ValueError("quantity must be greater than 0")
        self._quantity = value

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        if value <= 0:
            raise ValueError("price must be greater than 0")
        self._price = value


trade = Trade(
    trade_id="T1001",
    trader_id="TR101",
    symbol="AAPL",
    side=Side.BUY,
    quantity=10000,
    price=150.0,
    timestamp=1732800000,
)

@dataclass
class Alert(frozen=True):
    trade_id: str
    rule_name: str
    reason: str

    def print_alert(self) -> None:
        print(
            f"Trade {self.trade_id} broke rule "
            f"{self.rule_name}: {self.reason}"
        )
        
        
class Rules(ABC):
    
    @abstractmethod
    def evaluate(self, trade: Trade) -> Alert|None:
        pass
    
    # @property
    # @abstractmethod
    # def error_message(self) -> str:
    #     pass


class LargeTradeRule(Rules):
    def __init__(self, threshold):
        self.threshold = threshold
        
    def evaluate(self, trade:Trade):
        if trade.quantity * trade.price > self.threshold:
            return Alert(trade_id=trade.trade_id, 
                rule_name="LargeTradeRule", 
                reason=f"Notional is > than {self.threshold}")

            
    # @property
    # def error_message(self):
    #     return "Trade Notional is > 1M"


restricted_list = ["XYZ"]
class RestrictedSecurityRule(Rules):
    def __init__(self, restricted_list): 
        self.restricted_list = restricted_list
        
    def evaluate(self, trade:Trade):
        if trade.symbol in self.restricted_list:
            return Alert(trade_id=trade.trade_id, 
                rule_name="RestrictedSecurityRule", 
                reason=f"{trade.symbol} is restricted")
 

    # @property
    # def error_message(self):
    #     return  f"Trade Security {self.trade_security} in restriced list"
    

class ExcessiveQuantityRule(Rules):
    def __init__(self, qty_limit):
        self.qty_limit = qty_limit
        
    def evaluate(self, trade:Trade, ):
        if trade.quantity > self.qty_limit:
            return Alert(trade_id=trade.trade_id, rule_name="ExecessiveQtyRule", 
                reason=f"{trade.quantity} is greater than {self.qty_limit}") 

    # @property
    # def error_message(self):
    #     return "Trade Quantity is > 50K"

from collections import defaultdict, deque
class ExcessiveTradingFrequencyRule(Rules): 
    def __init__(self, limit_trades, timegap):
        self.map = defaultdict(deque)
        self.time_gap = timegap
        self.limit_trades = limit_trades
    
    def _checkHighFrequency(self, trade:Trade):
        dq = self.map[trade.trader_id]
        dq.append(trade.timestamp)
        first_timestamp = None
        if len(dq) > self.limit_trades: 
            first_timestamp = dq.popleft()
        if first_timestamp is not None and trade.timestamp-first_timestamp < self.time_gap:
            return True
        else:
            return False
                
    def evaluate(self, trade:Trade ):
        if(self._checkHighFrequency(trade)):    
            return Alert(
                trade_id=trade.trade_id, 
                rule_name="ExcessiveTradingFrequencyRule", 
                reason=f"Trade freuency too high for trader {trade.trader_id}")
       
passing_trade = Trade(
    trade_id="T1002",
    trader_id="TR101",
    symbol="AAPL",
    side=Side.BUY,
    quantity=100,
    price=100.0,
    timestamp=1732800001,
)

large_notional_trade = Trade(
    trade_id="T1003",
    trader_id="TR102",
    symbol="AAPL",
    side=Side.BUY,
    quantity=10_001,
    price=100.0,
    timestamp=1732800002,
)

restricted_security_trade = Trade(
    trade_id="T1004",
    trader_id="TR103",
    symbol="XYZ",
    side=Side.SELL,
    quantity=100,
    price=100.0,
    timestamp=1732800003,
)

excessive_quantity_trade = Trade(
    trade_id="T1005",
    trader_id="TR104",
    symbol="AAPL",
    side=Side.BUY,
    quantity=50_001,
    price=1.0,
    timestamp=1732800004,
)


trades = [passing_trade, large_notional_trade, restricted_security_trade, excessive_quantity_trade]

def main(trades):
    
    rulesList = [
        LargeTradeRule(1_000_000), 
        RestrictedSecurityRule(restricted_list), 
        ExcessiveQuantityRule(50_000),
        ExcessiveTradingFrequencyRule(100, 60)
    ]
    
    for trade in trades:
        for rule in rulesList:
            alert = rule.evaluate(trade)
            if alert is not None:
                alert.print_alert()
    
    
if __name__ == "__main__":
    main(trades)
    