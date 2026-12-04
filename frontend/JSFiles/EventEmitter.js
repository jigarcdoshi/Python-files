class EventEmitter { 

    constructor() { 
        this.events = new Map();
    }

    on(event, callback){ 
        const list = this.events.get(event) || []
        list.push(callback)
        this.events.set(event, list)
    }

    emit(event, data){ 
        const list = this.events.get(event) || [];
        list.forEach(callback => callback (data) )
    }

    off(event, callback) { 
        const list = this.events.get(event) || [];
        const flteredList = list.filter(cb => cb !== callback)
        this.events.set(event, flteredList)
    }

}


const eventEmitter = new EventEmitter()


function updateBlotter(price) {
  console.log("Blotter:", price);
}

function updatePnL(price) {
  console.log("P&L:", price);
}

// Subscribe both components
eventEmitter.on("priceUpdate", updateBlotter);
eventEmitter.on("priceUpdate", updatePnL);

// Simulate a WebSocket message
eventEmitter.emit("priceUpdate", 250);

// Unsubscribe the blotter
eventEmitter.off("priceUpdate", updateBlotter);

// Simulate another message
eventEmitter.emit("priceUpdate", 255);

const position = new Promise(resolve => resolve("New Position data"))
const trades = new Promise(resolve => resolve("New trades data"))
const pnl = new Promise((resolve, reject) => resolve("Issue with pnl"))


const results = myPromiseAll([position, trades, pnl])
results
.then(val=>console.log(val))
.catch(err => console.log("Error!!!", err))


function myPromiseAll(promises) {
 
  return new Promise((resolve, reject) => {
    if(promises.length === 0){ 
        resolve([]);
        return;
    }
    const results = [];
    let completed = 0;
    promises.forEach((promise, index) => {
        promise.then( (value)=> {
            results[index] = value;
            completed += 1
            if(completed === promises.length){
                resolve(results)
            }
        }).catch((error) =>
            reject(error)
        )
    }
    )
  });
}


function myPromiseRace(promises) {
    return new Promise((resolve, reject) => {
        promises.forEach(promise => 
            promise
            .then( val=> resolve(val) )
            .catch(err => reject("Erro!!!"+err))
            )
        }
    );
}


function myPromiseAllSettled(promises) {
  return new Promise((resolve) => {
    const results = [];
    let completed = 0;
    if(promises.length === 0) { 
        resolve([]);
        return
    }
    promises.forEach((promise, index) => {
        Promise.resolve(promise)
        .then(val => {
            results[index] = {
                status : "fulfilled", 
                value: val
            }
        }).catch( (err) => {
            results[index] = { 
                status: "rejected", 
                reason: err
            }
        }
        ).finally(()=> {
            completed += 1
            if(completed === promises.length) { 
                resolve(results)
            } 
        })
    })
  });
}

myPromiseAllSettled([position, pnl, trades]).then( val => console.log(JSON.stringify(val)))
// [
//   { status: "fulfilled", value: "Position data" },
//   { status: "rejected", reason: "Trade not found" },
//   { status: "fulfilled", value: "P&L data" }
// ]

const p = new Promise((resolve, reject) => {
    resolve("250");
});

p.then((value)=>{ 
    console.log(value)
}).catch(err => console.log(err))



async function limitConcurrency(tasks, limit) {
  if (!Number.isInteger(limit) || limit < 1) {
    throw new Error("Limit must be a positive integer");
  }

  const results = new Array(tasks.length);
  const promises = [];
  let nextIndex = 0;

  // Outer loop: Continue until all tasks finish
  while (nextIndex < tasks.length || promises.length > 0) {

    // Inner loop: Fill available concurrency slots
    while (nextIndex < tasks.length && promises.length < limit) {
      const index = nextIndex++;
      const task = tasks[index];

      const promise = Promise.resolve()
        .then(() => task())
        .then(value => ({
          index,
          status: "fulfilled",
          value
        }))
        .catch(error => ({
          index,
          status: "rejected",
          reason: error
        }));

      promises.push({ index, promise });
    }

    // Wait for the first running task to finish
    if (promises.length > 0) {
      const finished = await Promise.race(
        promises.map(item => item.promise)
      );

      // Store result at original task index
      results[finished.index] =
        finished.status === "fulfilled"
          ? { status: "fulfilled", value: finished.value }
          : { status: "rejected", reason: finished.reason };

      // Find and remove the completed Promise
      const position = promises.findIndex(
        item => item.index === finished.index
      );

      if (position !== -1) {
        promises.splice(position, 1);
      }
    }
  }

  return results;
}



async function retryLoop(fn, retries) {
  for (let i = 0; i <= retries; i++) {
    try {
      const result = await fn();
      return result;
    } catch (error) {
        if( i === retries) { 
            throw error;
        } 
        console.log("retrying.. ")
        await new Promise((resolve)=> {
            return setTimeout(resolve, (2**i) * 1000 )
        })
    }
}
}


function deepClone(source) { 

    function helper(s) {
        let t;
        const typed = typeof s;
        switch (typed) { 
            case "string": 
            case "number":
            case "boolean":
            case "undefined":
            case "bigint":
            case "symbol":{
                t = s
                break;
            }
            case "object": { 
                if (s === null ) { 
                    t = s; 
                } else if (Array.isArray(s)) { 
                    t = s.map(element => helper(element))
                } else if (typeof s === "object"){ 
                    t = {} 
                    for( const [key, value] of Object.entries(s)) 
                        t[key] = helper(value)
                }
                break;
            }
        }
        return t
    }             

    return helper(source)

}

console.log("-------------------------------");
console.log(deepClone("st"))
console.log(deepClone(123))
console.log(deepClone(true))
console.log(deepClone(null))
console.log(deepClone({}))
console.log(deepClone([]))
const original = {
  name: "AAPL",
  prices: [100, 200],
  details: {
    sector: "Technology"
  }
};

const cloned = deepClone(original);
console.log(cloned)
console.log("-------------------------------");


function expensiveCalculation(n) {
    console.log(n)
  console.log("Calculating...");
  return n * n;
}

const memoized = myMemoize(expensiveCalculation);
function myMemoize(fn){ 
    console.log(fn)
    const myMap = new Map();
    
    return function(...args) {
        const key = JSON.stringify(args)
        if(myMap.has(key)){ 
            return myMap.get(key)
        } else {
            console.log(args);
            const result = fn.apply(this, args)
            myMap.set(key, result)
            return result

        }
    }
    
}

memoized(5); // Calculates and returns 25
memoized(5); // Returns cached 25
memoized(8); // Calculates and returns 64


const socket = new WebSocket("ws://localhost:8080");

socket.onopen = () => {
  console.log("Connected");
//   socket.send(JSON.stringify({
//     type: "subscribe",
//     symbols: ["AAPL", "MSFT"]
//   }));
};

socket.onmessage = (event) => {
  const update = event.data;

  console.log("Received:", update);
};

socket.onerror = (error) => {
  console.error("WebSocket error:", error);
};

socket.onclose = () => {
  console.log("Disconnected");
};



class LRUCache { 

    constructor(capacity){
        if(capacity <= 0 ){ 
            throw new Error("Capacity must be greater than 0");
        } 
        this.capacity  = capacity
        this.cache = new Map()
    }

    get(key) { 
      
      if(!this.cache.has(key)){ 
        return -1 
      }
      let value = this.cache.get(key);
      this.cache.delete(key)
      this.cache.set(key, value)
      deleteAndInsertAtLast(key, value)
      return value
    }

    put(key, value) { 
      if(this.cache.has(key)){
         this.cache.delete(key)
      }

      this.cache.set(key, value);
      if(this.cache.size > this.capacity) { 
        let lruKey = this.cache.keys().next().value;
        this.cache.delete(lruKey)
      }

    }



}