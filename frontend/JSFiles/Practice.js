
const trades = [
  { symbol: "AAPL", side: "BUY", quantity: 100, price: 150 },
  { symbol: "MSFT", side: "BUY", quantity: 50, price: 300 },
  { symbol: "AAPL", side: "BUY", quantity: 40, price: 155 },
  { symbol: "AAPL", side: "SELL", quantity: 60, price: 160 },
  { symbol: "MSFT", side: "SELL", quantity: 20, price: 310 }
];


function aggregatePositions(trades) {
    let secMap = new Map();
    let result = {};

    trades.forEach(trade => {
        const { symbol, side, quantity, price} = trade;
        const {netQuantity, totalBuyValue, totalSellValue } = secMap.get(symbol) ?? { 
            netQuantity : 0,
            totalBuyValue: 0,
            totalSellValue: 0 
        }
        let sign = 1
        
        if( side === "SELL") { 
            sign = -1
        }

        secMap.set(symbol, {
            netQuantity: netQuantity + (sign) * quantity,
            totalBuyValue: side === "SELL" ? totalBuyValue : totalBuyValue + (quantity)*(price),
            totalSellValue: side === "BUY" ? totalSellValue : totalSellValue + (quantity)*(price) 
        });
         
    });

    for(const[key, value] of secMap) {
        result[key] = value
    }
    console.log(Array.from(secMap))
    console.log([...secMap])
    
    console.log(Object.fromEntries(secMap))

    return result

} 
console.log("-----------------------")
aggregatePositions(trades)


function myPromiseAny(promises) {
    
    let countError = 0;
    const finalResult = new Array(promises.length)
    return new Promise ((resolve, reject) => {
        if (promises.length === 0) { 
            return reject(new AggregateError([], "All promises were rejected"));
        }
        promises.forEach( (promise, index) => { 
            Promise.resolve(promise).then(val => {
                return resolve(val)
            }).catch( (err) => {
                countError += 1 
                finalResult[index] = err;
                if (countError === promises.length) {
                    return reject(finalResult)
                } 
            })
        })
    })
} 

function deepEqual(a, b) { 

    function helper(A, B){ 
        const aType = typeof A 
        const bType = typeof B 
        if (aType !== bType) {
            return false
        }
        switch (aType) { 
            case 'string':
            case "number": 
            case "bigint":
            case "boolean": 
            case "undefined":
            case "symbol": 
                return A === B 
            case "object": 
                if (A === null || B === null ) {
                    return A === B
                } 
                if (Array.isArray(A) !== Array.isArray(B)) {
                    return false;
                }
                if (Array.isArray(A) && Array.isArray(B)){
                    if( A.length !== B.length ){ 
                        return false 
                    } else { 
                        for( let i = 0; i < A.length; i++) {
                            if(!helper(A[i], B[i])) {
                                return false
                            }
                        }
                        return true 
                    }
                } else {
                    if (Object.keys(A).length !== Object.keys(B).length) {
                        return false
                    } else { 
                         for( const [key, value] of Object.entries(A)) {
                            if (Object.keys(B).indexOf(key)!==-1) {
                                if(!helper(value, B[key])){
                                    return false
                                }
                            } else{
                                return false
                            }
                         }
                        return true
                    }
                }
        }
    }

    return helper(a,b)

}


function f(data){ 
    let filtered_result = data

    return {
        filter(critera) {
            let regEx = new RegExp(critera);

            filtered_result = filtered_result.filter
                (element => regEx.test(element))
            return this
        },
        get result() {
            return filtered_result
        }
        
    }
}

let a = f(["aaple", "banana","chickoo"]).filter("a|n").filter("b").result
console.log(a)


function calculator(data) { 
    let finalValue = data
    return {
        add(num) { 
            finalValue += num 
            return this
        },
        subtract(num) { 
            finalValue -= num
            return this
        },
        multiply(num) { 
            finalValue *= num
            return this
        },
        divide(num) { 
            finalValue = finalValue/num
            return this
        },
        get result() { 
            return finalValue
        }
    }
}
const b = calculator(10)
  .add(5)
  .multiply(2)
  .subtract(4)
  .result; // 26
  console.log(b)


function counter() {
  let count = 0;

  return {
    increment() {
      count++;
      return this;
    },

    get result() {
      return count;
    }
  };
}

console.log(
  counter()
    .increment()
    .increment()
    .result
); // 2



function stringBuilder(data){ 
    let final = data 
    return { 
        trim() { 
            final = final.trim()
            return this
        },
        uppercase(){
            final = final.toUpperCase();
            return this
        },
        replace(source, target){
            final = final.replace(source, target)
            return this
        },
        get result() { 
            return final
        }
    }
}

stringBuilder("  hello world  ")
  .trim()
  .uppercase()
  .replace("WORLD", "CITADEL")
  .result;


function createQuery(data) { 
    let final = data;
    
    return { 
        filter(predicate) {
            const filtered = final.filter(predicate)
            return createQuery(filtered);
        },
        map(transform) {
            const newFinal = final.map(transform)
            return createQuery(newFinal);
        },
        take(n) {

            final = final.slice(0, n)
            return this;
        },
        get result(){ 
            return final 
        }
    }
}

let result = createQuery([1, 2, 3, 4, 5, 6])
  .filter(x => x % 2 === 0)
  .map(x => x * 10)
  .take(2)
  .result;

console.log(result); // [20, 40]

let base = createQuery([1, 2, 3, 4, 5]);

const aa = base.filter(x => x > 3).result;
const ba = base.filter(x => x % 2 === 0).result;

console.log(aa)
console.log(ba)

base = createQuery([1, 2, 3, 4, 5]);

const sb= base.map(x => x * 10).result
console.log(sb)



result = await chain(5)
  .add(3)
  .delay(1000)   
  .multiply(2)
  .result();

console.log(result); // 16

function chain(data) {
  let final = Promise.resolve(data);

  return {
    add(num) {
      final = final.then(value => value + num);
      return this
    },
    multiply(num) {
      final = final.then(value => value* num);
      return this
    },
    delay(ms){ 
        final = final.then( value => 
            new Promise(resolve => {
                setTimeout(()=>{resolve(value)}, ms)
            }));
        return this
    },
    result() {
      return final
    }
  };
}

console.log(result)
