from collections import deque, defaultdict

class PubSubBroker:

    def __init__(self):
        self.map = defaultdict(set)

    def onSubscribe(self, topic, callback):
        self.map[topic].add(callback)
        
    def onUnsubscribe(self, topic, callback):
        if topic not in self.map: 
            return
        self.map[topic].discard(callback)
        if not self.map[topic]:
            del self.map[topic]

    def onPublish(self, topic, message):
        if topic not in self.map:
            return
        for callback in self.map[topic]:
            callback(message)


class TradeBlotter:

    def __init__(self, broker):
        self.broker = broker

    def subscribe(self, topic):
        self.broker.onSubscribe(topic, self.on_message)

    def unsubscribe(self, topic):
        self.broker.onUnsubscribe(topic, self.on_message)

    def on_message(self, message):
        print("Trade Blotter:", message)

class RiskBlotter:

    def __init__(self, broker):
        self.broker = broker

    def subscribe(self, topic):
        self.broker.onSubscribe(topic, self.on_message)

    def unsubscribe(self, topic):
        self.broker.onUnsubscribe(topic, self.on_message)

    def on_message(self, message):
        print("Risk Blotter:", message)

class TradePublisher:

    def __init__(self, broker):
        self.broker = broker

    def publish(self, topic, message):
        self.broker.onPublish(topic, message)

broker = PubSubBroker()

trade_blotter = TradeBlotter(broker)
risk_blotter = RiskBlotter(broker)

publisher = TradePublisher(broker)

trade_blotter.subscribe("trades")
risk_blotter.subscribe("trades")

publisher.publish("trades", {
    "symbol": "AAPL",
    "price": 250,
    "qty": 100
})

trade_blotter.unsubscribe("trades")
risk_blotter.unsubscribe("trades")