from dataclasses import dataclass, field
from enum import Enum
from abc import ABC, abstractmethod
from collections import defaultdict


class ItemCategory(Enum):
    COOKIES = "COOKIES" 
    SNACK = "SNACK"
    DRINK = "DRINK"
    HEALTHDRINK = "HEALTHDRINK"

@dataclass
class Items:
    itemName: str
    itemCount: int
    itemtype: ItemCategory

class MachineError(Exception):
    pass

class MachineState(ABC):
    def __init__(self): 
        pass
    
    def insert_money(self, machine): 
        raise MachineError("Cannot insert Money in this state")
    
    def select_item(self,key, machine): 
        raise MachineError("Cannot Select Item in this state")
            
    def dispatch_item(self, key, machine): 
        raise MachineError("Cannot dispatch item in this state") 

    def cancel(self, machine): 
        raise MachineError("Canot Cancel in this state")

class IdleState(MachineState): 
    def insert_money(self, machine): 
        machine.state = HasMoneyState()

class HasMoneyState(MachineState): 
    def select_item(self, key, machine):
        if( key not in machine.items):
            raise MachineError("Invalid selected key")
        else:
            machine.state = DispsensingItemState()
    def cancel(self, machine):
        print("Returning Money")
        machine.state = IdleState()

class DispsensingItemState(MachineState): 
    def dispatch_item(self, key, machine):
        item = machine.items[key]
        if item.itemCount == 0: 
            machine.state = HasMoneyState()
            raise MachineError("No item available for selected Key. Select Other key")
                            
        machine.items[key].itemCount -= 1 
        machine.state = IdleState()


@dataclass 
class Machine():
    items: dict[str, Items] = field(default_factory=dict)
    state = field(default_factory=IdleState)
    
    def add_new_item(self,
        key:str, name:str, category:ItemCategory, count:int):
        self.items[key] = Items(name, count, category)

    def insert_money(self, amount): 
        self.state.insert_money(self, amount)

    def select_item(self, key): 
        self.state.select_item(key, self)

    def dispatch_item(self, key): 
        self.state.dispatch_item(key, self)

    def cancel(self): 
        self.state.cancel(self)