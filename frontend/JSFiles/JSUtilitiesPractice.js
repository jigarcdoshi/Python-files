function printHello(name) {

    console.log("Hello !!!! " + name);

}

const debounceHello = debounce(printHello, 300)
debounceHello("Jigar")
debounceHello("Hima")
debounceHello("Diva")
debounceHello("Rivaan")


function debounce(fn, ms) {
    let timer; 
    return function(...args){ 
        console.log("Called debounceHello with args"+args +"at timer" + timer);
        if (timer !== undefined )
            clearTimeout(timer);
        timer = setTimeout( ()=> fn(...args), ms)
    }
}


function throttle(fn, delay){ 
    let lastExecuted = -Infinity
    return function(...args) { 
        const now = Date.now()
        if( now - lastExecuted >= delay ){ 
            lastExecuted = now
            return fn.apply(...args)
        }
    }

}


const promiseA = new Promise(resolve => resolve("Done Promise A"));
const promiseB = new Promise(resolve => resolve("Done Promise B"));


const promiseC = new Promise(( _, reject) => reject("Error with C"));
const promiseD = new Promise(resolve => resolve("Done Promise B"));
const promises = [promiseA, promiseB, promiseC, promiseD]

myPromiseAll(promises)
.then((messages) => messages.forEach(message => console.log(message)))
.catch(err => console.log(err))

function myPromiseAll(promises) { 

    let result = [];
    let counter = 0;
    return new Promise((resolve, reject) => {
        if (promises.length === 0){ 
            return resolve([])
        }
        promises.forEach( (promise,index) => {
            promise.then(val => {
                counter+=1
                result[index] = val;
                if(counter === promises.length){
                    resolve(result)
                } 
            }).catch(err => reject(err) )
        })
    });
}


function myPromiseAny(promises) { 

    let counter = 0;
    const errors = [];

    return new Promise((resolve, reject)=> { 
        promises.forEach((promise, index) => { 
            Promise.resolve(promise)
            .then(val => { 
                resolve(val)
            }).catch(err =>  {
                counter += 1 
                errors[index] = err
                if (counter === promises.length) {
                    reject(errors)
                }
            })
        })
    })
}

