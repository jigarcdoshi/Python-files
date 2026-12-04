
const { WebSocketServer, WebSocket } = require("ws");

const server = new WebSocketServer({ port: 8080 });

const prices = {
  AAPL: 195.20,
  MSFT: 420.50,
  NVDA: 135.10,
  GOOGL: 175.30,
  AMZN: 205.60,
  META: 580.25,
  TSLA: 250.40,
  JPM: 225.10,
  GS: 510.75,
  AMD: 145.80
};

server.on("connection", (socket) => {
  console.log("Client connected");

  const intervalId = setInterval(() => {
    for (const symbol of Object.keys(prices)) {
      // Simulate a small random price movement
      const change = (Math.random() - 0.5) * 2;

      prices[symbol] = Number(
        Math.max(0.01, prices[symbol] + change).toFixed(2)
      );

      if (socket.readyState === WebSocket.OPEN) {
        socket.send(JSON.stringify({
          type: "priceUpdate",
          symbol,
          price: prices[symbol],
          timestamp: new Date().toISOString()
        }));
      }
    }
  }, 200);

  socket.on("close", () => {
    clearInterval(intervalId);
    console.log("Client disconnected");
  });
});

console.log("Mock WebSocket server listening on ws://localhost:8080");
