type Trade = {
    id: number;
    symbol: string;
    price: number;
    quantity: number;
};

type TradeSummary = {
    symbol: string;
    totalQuantity: number;
    totalNotional: number;
    vwap: number;
};

const trades: Trade[] = [
  { id: 1, symbol: "AAPL", price: 180, quantity: 10 },
  { id: 2, symbol: "MSFT", price: 400, quantity: 5 },
  { id: 3, symbol: "AAPL", price: 185, quantity: 20 },
  { id: 4, symbol: "GOOGL", price: 150, quantity: 8 },
  { id: 5, symbol: "MSFT", price: 395, quantity: 12 },
];

declare function filterTradesBySymbol(
    trades: Trade[],
    symbol: string
): Trade[];

declare function sortTradesByPrice(
    trades: Trade[],
    direction: "asc" | "desc"
): Trade[];

declare function aggregateTrades(
    trades: Trade[]
): TradeSummary[];


function sortTradesByPrice(trades:Trade[], direction: "asc" | "desc"):Trade[] { 
    const sign = direction === "asc" ? 1 : -1

    return [...trades].sort( (a,b)=> (sign)*(a.price - b.price) )

}
function filterTradesBySymbol(
    trades: Trade[],
    symbol: string
): Trade[] { 
    return trades.filter((trade:Trade) => trade.symbol === symbol )
}

function fetchTrade(trade:Trade): Promise<Trade> { 
    return new Promise( (resolve, reject) => {
        setTimeout( () => { 
            if (trade.id < 0 || trade.price < 0 || trade.quantity < 0 || trade.symbol === "") { 
                reject(new Error("Dropping invalid trade"))
            } else { 
                resolve(trade)
            }
        }, 1000 )
    })
}

async function loadAndProcessTrades(
    trades: Trade[],
    symbol: string,
    direction: "asc" | "desc"
): Promise<{
    trades: Trade[];
}> {
    const promises = trades.map((trade) => fetchTrade(trade));

    const validTradesResponse:PromiseSettledResult<Trade>[] = await Promise.allSettled(promises)
    
    console.log(validTradesResponse)
    
    const validtrades:Trade[] = [];

    for( const response of  validTradesResponse) { 
        if (response.status == "fulfilled") { 
            validtrades.push(response.value);
        } else { 
            console.log("Invalid trade detected");
        }
    }

    const fileteredTrades = filterTradesBySymbol(validtrades, symbol)
    const sortedTrades = sortTradesByPrice(fileteredTrades, direction)
    return { 
        trades: sortedTrades
    }
     
}


async function main() { 

    const result = await loadAndProcessTrades(
        trades,
        "AAPL",
        "desc"
    );
    console.log(result)

}

main();
export {};