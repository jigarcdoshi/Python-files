/*
Problem: Implement a function that filters trades by symbol and sorts the results by price.
Requirements
- Symbol matching must be case-insensitive.
- Empty search text returns all trades.
- Support ascending and descending price order.
- Do not mutate the input.
- Return a properly typed Trade[]
*/

// type Trade = {
//   id: string;
//   symbol: string;
//   price: number;
//   quantity: number;
// };
// const trades: Trade[] = [
//   { id: "1", symbol: "AAPL", price: 180, quantity: 10 },
//   { id: "2", symbol: "MSFT", price: 400, quantity: 5 },
//   { id: "3", symbol: "AAPL", price: 185, quantity: 20 },
// ];



// function filterAndSortTrades(
//   trades: Trade[],
//   search: string,
//   direction: "asc" | "desc"
// ): Trade[] {
//   const sign:number = direction == "asc" ? 1: -1 

//     return [...trades]
//     .filter(trade => trade.symbol === search.toUpperCase())
//     .sort((a,b) => {
//         const priceDifference = sign * (a.price - b.price);
//         if (priceDifference !== 0) {
//             return priceDifference;
//         }
//         return b.quantity - a.quantity;
//     });
// }
// console.log(
//   filterAndSortTrades(trades, "aapl", "desc")
// );



type Trade = {
  symbol: string;
  price: number;
  quantity: number;
};

type TradeSummary = {
  symbol: string;
  totalQuantity: number;
  vwap: number;
};

const trades: Trade[] = [
  { symbol: "AAPL", price: 100, quantity: 10 },
  { symbol: "AAPL", price: 110, quantity: 20 },
  { symbol: "MSFT", price: 300, quantity: 5 },
];
 

function aggregateTrades(
  trades: Trade[]
): TradeSummary[] {
    let trade_map = new Map<
        string, 
        {quantity:number, notional:number}>
        ();

    for( let i = 0; i < trades.length; i++) { 
        const { symbol, price, quantity } = trades[i];
        let current = trade_map.get(symbol) ??  
        {
            quantity: 0,
            notional: 0
        }
        current.quantity += quantity
        current.notional += price * quantity

        trade_map.set(symbol, {
            quantity: current.quantity, 
            notional: current.notional
        } )
    }
    const trade_summary: TradeSummary[] = [];
    
    for( const [key,totals] of trade_map){ 
        const trade_summ:TradeSummary = {
            "symbol": key,
            "totalQuantity": totals.quantity,
            "vwap" : totals.notional / totals.quantity
        }

        trade_summary.push(trade_summ)
        
    }
   return trade_summary;
}

console.log(aggregateTrades(trades))

/* 
Follow-ups:
- How would you handle invalid or zero quantities?
i will check if qty <= 0 then i will make sure anywhwere where 
it is used in denomiator is handeld  
- How would you process incoming trades incrementally?
 i would move the creation of map out of aggregate funciton, the incoming trade 
 will become part of map outsode this function and in thsi function we will just loop over
 map and return the result. 
- How would you maintain aggregates for millions of records?
 - if there are millions of records, it is not viable to have it in memory, the main idea
 woudl be to do SQl side operations for this 
- Why might floating-point precision matter in financial applications?
  real applcations dela with real money, and hence it coule be in decimal

*/


type Trade2 = {
  id: number;
  symbol: string;
  price: number;
};

function fetchTrade(
  tradeId: number
): Promise<Trade2> {
    return new Promise<Trade2>( (resolve, reject) => {
        setTimeout(()=>{
            if( tradeId > 0 ) { 
                resolve({
                    id: tradeId,
                    symbol: "AAPL",
                    price: 150
                })
            } else { 
                reject( new Error("Trade Id is incorrect"))
            }
        }, 100)
    });
}

function getfetchData() {
    fetchTrade(123)
    .then( (trade:Trade2) => console.log(trade) )
    .catch( (error:Error)=> console.log(error))
    .finally(()=> { console.log("Request completed")})
}


async function getData() {
  try {
    const response = await fetch('https://jsonplaceholder.typicode.com/todos/1');
    // console.log(response)
    // Check if the HTTP status is in the 200-299 range
    if (!response.ok) {
      throw new Error(`HTTP error! Status: ${response.status}`);
    }
    
    const data = await response.json();
    console.log(data);
  } catch (error) {
    console.error('Fetch failed:', error);
  }
}

async function processTrades(tradeId:number): Promise<void> { 
    console.log("in process Trade");
    try {
        const response = await fetchTrade(tradeId);
        console.log(response.id);
        console.log(response.price);
        console.log(response.symbol);
    } catch(error) {
        console.log("Error Processing trade", error);
    } finally {
        console.log("Processing complete");
    }
}

// getData()
processTrades(123);
// processTrades(-1);

function fetchTrade2(tradeId: number): Promise<Trade2> { 
    return new Promise<Trade2>((resolve, reject) => { 
         setTimeout( ()=>{
            if(tradeId > 0) {
                resolve({
                    id: tradeId,
                    symbol: "AAPL", 
                    price: 100 
                })
            } else { 
                reject ( new Error("Trade Id is incorrect"))
            }}, 1000 ) 
        });
}


async function fetchTradesSequentially(tradeIds: number[]): Promise<PromiseSettledResult<Trade2>[]>{ 
   const start = Date.now()
    let trades:PromiseSettledResult<Trade2>[] = []
    try {
        const promises = tradeIds.map(id=> fetchTrade2(id))
        trades = await Promise.allSettled(promises)
    } catch( error ){
        console.log("Error retriving trade", error)
    } 

    console.log("Done fetching all trades")
    const end = Date.now()
    console.log(end-start)
    return trades
}
    

async function main() {
  const result = await fetchTradesSequentially([123, 45, -1]);
  console.log(result);
  const result2 = await fetchTradesParallel([222, 234, -12] );
  console.log(result2);
}

main();


async function fetchTradesParallel(
    tradeIds: number[]
): Promise<Trade2[]> {

    const promises = tradeIds.map(id => fetchTrade2(id));

    const results = await Promise.allSettled(promises);

    const trades: Trade2[] = [];

    for( const result of results) { 
        if(result.status === 'fulfilled'){ 
            trades.push(result.value)
        } else { 
            console.log(result.reason)
        }
    }
 
    return trades;
}


function filterTradesBySymbol(
    trades: Trade6[],
    symbol: string, 
): Trade6[] { 

    return  trades.filter(trade => 
        (trade.symbol).toUpperCase() === (symbol).toUpperCase())
}

function sortTradesByPrice(
    trades: Trade6[],
    direction: "asc" | "desc"
): Trade6[] {
    const sign = direction === "asc" ? 1 : -1 
    return [...trades].sort((a,b) => sign * (a.price-b.price))
}
type Trade6 = {
    id: number;
    symbol: string;
    price: number;
    quantity: number;
}; 

const trades6: Trade6[] = [
    { id: 1, symbol: "AAPL", price: 150, quantity: 10 },
    { id: 2, symbol: "MSFT", price: 300, quantity: 5 },
    { id: 3, symbol: "AAPL", price: 160, quantity: 20 },
    { id: 4, symbol: "GOOG", price: 120, quantity: 8 }
];

type TradeSummary6 = {
    symbol: string;
    totalQuantity: number;
    totalNotional: number;
};

function aggregateTrades6(trades: Trade6[]): TradeSummary6[] {
    let trade_map = new Map<string, 
        { totalquantity: number, 
          notional: number
        }>();
    
    for( const trade of trades) { 
        const current = trade_map.get(trade.symbol) ?? {
            totalquantity: 0,
            notional: 0 
        }

        current.totalquantity += trade.quantity
        current.notional += trade.price * trade.quantity
        trade_map.set(trade.symbol, current)

    }

    const result = [] 
    for (const [symbol, value] of trade_map) {
        result.push({
            "symbol": symbol, 
            "totalQuantity": value.totalquantity,
            "totalNotional": value.notional
        })
        console.log(symbol, value )
    }

    return result
    // Your implementation
}

aggregateTrades6(trades6);

export {};