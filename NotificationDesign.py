from dataclasses import dataclass, field
from abc import ABC, abstractmethod
from enum import Enum
from collections import defaultdict 


class EventEmitter():
    def __init__(self): 
        self.user_notification_map:dict[str, dict[str, callable]] = {}
        
    def on_subscribe(self, user_id, method_id, callback):
        notification_map:dict[str, callable] = {}
        if user_id in self.user_notification_map:
            notification_map = self.user_notification_map[user_id]
        
        notification_map[method_id] = callback    
        self.user_notification_map[user_id] = notification_map 
        
    def on_unsubscribe(self, user_id, method_id):
        if user_id not in self.user_notification_map:
            return ValueError()
        notification_map = self.user_notification_map[user_id]
        del notification_map[method_id]
        
        if not len(notification_map):
            del self.user_notification_map[user_id]
        else:
            self.user_notification_map[user_id] = notification_map
    
    def onEvent(self, user_id):
        notification_map  = self.user_notification_map[user_id]
        for c in notification_map.values():
            try:
                c()
            except:
                print("Notification failed")
                
        print(f"{user_id} notified")
        
class User(): 
    def __init__(self, user_id, eventEmitter):
        self.user_id = user_id
        self.eventEmitter = eventEmitter
        
    def add_notification(self, method_id, callback): 
        self.eventEmitter.on_subscribe(self.user_id, method_id, callback)
        
    def remove_notification(self, method_id):
        self.eventEmitter.on_unsubscribe(self.user_id, method_id)