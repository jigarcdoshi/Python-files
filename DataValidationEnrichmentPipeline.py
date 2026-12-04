from dataclasses import dataclass, field
from abc import ABC, abstractmethod
from enum import Enum
from collections import defaultdict


class Rules(ABC):
   
    @abstractmethod
    def execute_rule(self):
        pass 

class RuleF(Rules):
    pass
class RuleA(Rules):
    pass
class RuleB(Rules):
    pass
class RuleC(Rules):
    pass
class RuleD(Rules):
    pass 
class RuleE(Rules):
    pass 
    
adj_list = { 
    "A" : [],
    "B" : [],
    "C" : ["A", "B"],
    "D" : ["C"],
    "E" : [],
    "F" : ["D", "E"]       
}

rule_resigtry = { 
    "A" : RuleA(),
    "B" : RuleB(),
    "C" : RuleC(),
    "D" : RuleD(),
    "E" : RuleE(),
    "F" : RuleF(),
}

class Pipeline():
    def __init__(self):
        self.rule_registry: dict[str, Rules] = {}
        self.adjacencyList: dict[str, list[str]] = {}
        
    def add_rule(self, rule_id:str, ruleInstance:Rules):
        self.rule_registry[rule_id] = ruleInstance
    
    def add_dependency(self, rule_id:str, dependency_list:list[str]):
        self.adjacencyList[rule_id] = dependency_list
    
       