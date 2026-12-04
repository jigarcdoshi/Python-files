from dataclasses import dataclass, field
from enum import Enum
from decimal import Decimal

class Side(Enum):
    BUY = "BUY"
    SELL = "SELL"

class OrderStatus(Enum): 
    OPEN = "OPEN"
    PARTIAL = "PARTIAL"
    FILLED = "FILLED"
    CXL = "CANCELLED"

class OrderError(Exception):
    pass 

@dataclass
class Order: 
    order_id:str
    security:str
    side:Side
    price:Decimal
    qty:int
    execution_qty: int= field(default=0, init=False)
    status:OrderStatus = field(default=OrderStatus.OPEN, init=False) 

    def __post_init__(self):
        if self.qty < 0 or self.price < 0: 
            raise OrderError("Qty or Price cannot be less than 0")
        if not isinstance(self.side, Side): 
            raise OrderError("Side is not BUY or SELL.")
    
    @property
    def remaining_qty(self)->int: 
        if self.status == OrderStatus.CXL:
            return 0
        return self.qty - self.execution_qty
    
    def on_execute(self, execution_qty: int) -> None:
        if self.status in (
            OrderStatus.FILLED,
            OrderStatus.CXL
        ):
            raise OrderError("Order is no longer active")

        if not 0 < execution_qty <= self.remaining_qty:
            raise OrderError("Invalid execution quantity")

        self.execution_qty += execution_qty

        if self.remaining_qty == 0:
            self.status = OrderStatus.FILLED
        else:
            self.status = OrderStatus.PARTIAL

    def on_cancel(self) -> None:
        if self.status in (
            OrderStatus.FILLED,
            OrderStatus.CXL
        ):
            raise OrderError("Order cannot be cancelled")

        self.status = OrderStatus.CXL

buy_order = Order(
    order_id="B123",
    security="AAPL",
    side=Side.BUY,
    price=Decimal("105.00"),
    qty=100
)


sell_order = Order(
    order_id="S123",
    security="AAPL",
    side=Side.SELL,
    price=Decimal("105.00"),
    qty=50
)
# print(order.status)         # OPEN
# print(order.remaining_qty)  # 100

# order.on_execute(40)

# print(order.status)         # PARTIAL
# print(order.execution_qty)   # 40
# print(order.remaining_qty)  # 60

# order.on_execute(30)

# print(order.status)         # PARTIAL
# print(order.execution_qty)   # 70
# print(order.remaining_qty)  # 30

# order.on_cancel()

# print(order.status)         # CANCELLED
# print(order.execution_qty)   # 70
# print(order.remaining_qty)  # 0

@dataclass(frozen=True)
class Trade():
    trade_id:str
    buy_ord_id:str
    sell_ord_id:str
    qty:int 
    price:Decimal

def printOrder(order):
    print(order.order_id)
    print(order.side)
    print(order.security)
    print(order.status)
    print(order.execution_qty)
    print(order.remaining_qty)


if buy_order.price >= sell_order.price and buy_order.security == sell_order.security:
    tradeQty = min(
        buy_order.remaining_qty, 
        sell_order.remaining_qty)
    
    trade = Trade(trade_id="T123", 
        buy_ord_id=buy_order.order_id, 
        sell_ord_id=sell_order.order_id,
        qty=min(buy_order.qty, sell_order.qty),
        price=buy_order.price
    )

    buy_order.on_execute(tradeQty)
    sell_order.on_execute(tradeQty)

    printOrder(buy_order)
    printOrder(sell_order)
    
class MatchingEngine(): 
    def match(self, incoming_order:Order, resting_order:Order):
        if not (incoming_order.security == resting_order.security):
            return None 
        if incoming_order.side == resting_order.side:
            return None
        trade = None
        if incoming_order.side == Side.BUY:
            buy_order = incoming_order
            sell_order = resting_order
        else:
            buy_order = resting_order
            sell_order = incoming_order

        trade_price = resting_order.price 
                
        if buy_order.price < sell_order.price:
            return None
        
        if incoming_order.remaining_qty <= 0 or resting_order.remaining_qty <= 0:
            return None

        if incoming_order.status in (OrderStatus.FILLED, OrderStatus.CXL):
            return None

        if resting_order.status in (OrderStatus.FILLED, OrderStatus.CXL):
            return None
        
        trade = Trade(trade_id="T123", 
            buy_ord_id=buy_order.order_id, 
            sell_ord_id=sell_order.order_id,
            qty=min(incoming_order.remaining_qty, resting_order.remaining_qty),
            price=trade_price)

        if trade is not None:
            incoming_order.on_execute(trade.qty)
            resting_order.on_execute(trade.qty)

        return trade

import heapq

class Orderbook(): 
    def __init__(self):
        self.buy_heap = []
        self.sell_heap = []
        self.seq_count = 0
        self.engine = MatchingEngine()
 
    def incoming_orders(self, order:Order):
        self.seq_count += 1
        
        
        resting_order = None

        if order.side == Side.BUY: 
            heapq.heappush(self.buy_heap, (-1*order.price, self.seq_count, order))
            if( len(self.sell_heap)):
                top_sell_order = self.sell_heap[0][2]
                if order.price >= top_sell_order.price:
                    resting_order = top_sell_order
        else: 
            heapq.heappush(self.sell_heap, (order.price, self.seq_count, order))
            if(len(self.buy_heap)):
                top_buy_order = self.buy_heap[0][2]
                if top_buy_order.price >= order.price:
                    resting_order = top_buy_order

        if(resting_order):
            self.engine.match(incoming_order=order, resting_order=resting_order)


        