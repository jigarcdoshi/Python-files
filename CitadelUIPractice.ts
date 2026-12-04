console.log("Hello World!");
interface Trade2 { 
    id: number,
    symbol: string,
    price: number, 
    qty:number
}

const trades: Trade2[]= [
  { id: 1, symbol: "AAPL", price: 180, qty: 10 },
  { id: 2, symbol: "MSFT", price: 400, qty: 5 },
  { id: 3, symbol: "AAPL", price: 185, qty: 20 },
];
let filter_trades = trades.filter(
    (trade:Trade2) => trade["symbol"] === "AAPL"
);
console.log(filter_trades);

const map_trades = trades.map( 
    trade => {
        return {
            "symbol": trade.symbol, 
            "notional": trade.price * trade.qty
        } 
    }
);
console.log(map_trades);

const reduce_trades = trades.reduce(
    (total:number, trade:Trade2) => {
        total += trade.qty * trade.price
        return total
    }, 0
)
console.log(reduce_trades)

const sorted_trades = [...trades].sort(
    (tradeA, tradeB) => tradeB.price-tradeA.price
)
console.log(sorted_trades)



type TradeSide = "BUY" | "SELL";

interface Trade {
  id: string;
  symbol: string;
  side: TradeSide;
  price: number;
  quantity: number;
  timestamp?: number;
  notional?: number;
}


const trades2: Trade[]= [
  { id: "1", symbol: "AAPL", side: "BUY", price: 180, quantity: 10 },
  { id: "2", symbol: "MSFT", side: "SELL", price: 400, quantity: 5 },
  { id: "3", symbol: "AAPL", side: "BUY", price: 185, quantity: 20 },
];

// TODO 1:
// Write a function that calculates notional.
function calculate_notional(trades: Trade[]) { 
    const notional_trades = trades.map(
        (trade:Trade) => { 
            return {
            ...trade, 
            "notional": trade.quantity * trade.price
        }
    })
    console.log(notional_trades);

    trades2.forEach(trade => trade.notional = trade.quantity*trade.price)
    console.log(trades2)
}
calculate_notional(trades2)
// TODO 2:
// Write a function that accepts only BUY trades.

function buy_trades(){

    const filter_trades = trades2.filter(trade => trade.side === "BUY" )
    return filter_trades

}

// TODO 3:
// Write a generic function that returns
// the first element of any typed array.
function generic_function<T>(arr:T[]): T | undefined { 
    return arr[0]
}
/*
Follow-up questions:
- Why does first return T | undefined?
    the array cna be empty array so returning arr[0] could be undefined

- How would you restrict a function parameter to valid trade sides?
    the funciton parameter can be typed to TradeSide 
    function ( side:TradeSide)  .. does this work ?

- What is the difference between unknown and any?
    dont know about unknown, any is of any type including undefined and Null 

- When would you use a discriminated union instead of optional properties?
    - dont know 
*/
