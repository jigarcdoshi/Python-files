from dataclasses import dataclass, field
from abc import ABC, abstractmethod
from enum import Enum
from collections import defaultdict

class Side(Enum):
    BUY = "BUY"
    SELL = "SELL"
    
class OrderStatus(Enum):
    NEW = "NEW"
    PARTIAL_FILL = "PARTIAL_FILL"
    FILLED = "FILLED"
    CANCELLED = "CANCELLED"
        
class OrderState(ABC): 
    
    @abstractmethod
    def on_execute(self, order:Order, qty:int):
        pass 
        
    @abstractmethod
    def on_cancel(self, order:Order):
        pass 
    
    @abstractmethod
    def on_modify(self, order:Order, qty:int):
        pass
     
    @abstractmethod
    def get_status(self):
        pass 

class NewState(OrderState):
    def on_execute(self, order, qty):
        if qty < 0: 
            return Alert(order.order_id, Action.EXECUTE_ORDER, 'Execute qty cannot be negative')
        if qty > order.remaining_qty: 
            return Alert(order.order_id, Action.EXECUTE_ORDER, 'Cannot fill more than remaining qty')
        if qty <= order.remaining_qty:
            order.filled_quantity += qty
            if order.remaining_qty:
                order.state = PartialFilledState()
            else: 
                order.state = FilledState()
            
    def on_cancel(self, order):
        order.state = CancelledState()

    def on_modify(self, order:Order, qty:int):
        order.quantity = qty
        
        
    def get_status(self):
        return OrderStatus.NEW
        
class PartialFilledState(OrderState):
    def on_execute(self, order, qty):
        if qty < 0: 
            return Alert(order.order_id, Action.EXECUTE_ORDER, 'Execute qty cannot be negative')
        if qty > order.remaining_qty: 
            return Alert(order.order_id, Action.EXECUTE_ORDER, 'Cannot fill more than remaining qty')
        if qty <= order.remaining_qty:
            order.filled_quantity += qty
            if order.remaining_qty:
                order.state = PartialFilledState()
            else: 
                order.state = FilledState()

    def on_cancel(self, order):
        # assuming we keep ramining qty as it is for some use we dont need to update qty
        order.state = CancelledState()
        

    def on_modify(self, order:Order, qty:int):
        if qty < order.filled_quantity:
            return Alert(order.order_id, Action.MODIFY_ORDER, "Cannot modify qty to less than already filled qty")
        order.quantity = qty
        if order.remaining_qty:
            order.state = PartialFilledState()
        else:
            order.state = FilledState()
    
    def get_status(self):
        return OrderStatus.PARTIAL_FILL
    
class FilledState(OrderState):
    def on_execute(self, order, qty):
        return Alert(order.order_id, Action.EXECUTE_ORDER, "Cannot execute already filled Order")
    
    def on_cancel(self, order):
        return Alert(order.order_id, Action.CANCEL_ORDER, "Cannot cancel already filled Order")
            
    def on_modify(self, order, qty:int):
        return Alert(order.order_id, Action.MODIFY_ORDER, "Cannot modify already filled Order")

    def get_status(self):
        return OrderStatus.FILLED
    
class CancelledState(OrderState):
    def on_execute(self, order, qty):
        return Alert(order.order_id, Action.EXECUTE_ORDER, "Cannot execute already cancelled Order")
    
    def on_cancel(self, order):
        return Alert(order.order_id, Action.CANCEL_ORDER, "Cannot cancel already cancelled Order")
            
    def on_modify(self, order, qty:int):
        return Alert(order.order_id, Action.MODIFY_ORDER, "Cannot modify already cancelled Order")

    def get_status(self):
        return OrderStatus.CANCELLED
    
class OrderError(Exception): 
    pass

class Order:
    def __init__(self, order_id: str, symbol: str,
                 side: Side, quantity: int, price: float):
        self.order_id = order_id
        self.symbol = symbol
        self.side = side
        self.filled_quantity = 0
        self.state = NewState()
        self.quantity = quantity
        self.price = price
    
    @property
    def quantity(self):
        return self._quantity
    
    @quantity.setter
    def quantity(self, val:int)->int:
        if val < 0: 
            raise OrderError("Quantity cannot be negative")
        self._quantity = val
        
    @property
    def price(self):
        return self._price
    
    @price.setter
    def price(self, val:float)->float:
        if val <= 0: 
            raise OrderError("Price cannot be negative")
        self._price = val
        
    @property
    def status(self): 
        return self.state.get_status(self)

    @property
    def remaining_qty(self): 
        return self.quantity - self.filled_quantity
    
    def execute(self, qty):
        self.state.on_execute(self, qty)
    
    def modify(self, qty):
        self.state.on_modify(qty)
    
    def cancel(self):
        self.state.on_cancel(self)

class Action(Enum):
    MODIFY_ORDER = "MODIFY_ORDER"
    EXECUTE_ORDER = "EXECUTE_ORDER"
    CANCEL_ORDER = "CANCEL_ORDER"
    GET_ORDER_DETAILS = "GET_ORDER_DETAILS"
    
@dataclass(frozen=True)
class Alert:
    order_id: str 
    action: Action
    reason: str
    
    def print_alert(self):
        print(f"{self.action} on {self.order_id} failed due to {self.reason}" )


class OrderManager():
    def __init__(self):
        self.orders: dict[str, Order] = {}

    def add_order(self, order:Order):
        self.orders[order.order_id] = order
        
    def get_all_orders(self):
        return self.orders                 
    
    def get_order_details(self, order_id)->Order|None:
        if order_id not in self.orders:
             alert = Alert(order_id=order_id,
                action=Action.GET_ORDER_DETAILS,
                reason="Order not in system")
             alert.print_alert()
        return self.orders[order_id]
    
    def order_execute(self, order_id, qty):
        order = self.get_order_details(order_id)
        if order is not None:
            execute = order.execute(qty)    
            if execute is Alert:
                execute.print_alert()
              
    def order_modify(self, order_id, qty):
        order = self.get_order_details(order_id)
        if order is not None:
            modify = order.modify(qty)    
            if modify is Alert:
                modify.print_alert()
    
    def order_cancel(self, order_id):
        order = self.get_order_details(order_id)
        if order is not None:
            cancel = order.cancel()    
            if cancel is Alert:
                cancel.print_alert()