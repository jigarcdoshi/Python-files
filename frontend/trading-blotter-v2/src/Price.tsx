import { useState, useEffect, useRef } from "react";

function search(word: string) {
    console.log("Searching ", word)
}

function debounce(fn: any, delay: number) {
    let timer: any;

    return function (...args: any[]) {
        clearTimeout(timer);
        timer = setTimeout(() => fn(...args), delay)
    }

}

const debouncedSearch = debounce(search, 300)
debouncedSearch("A")
debouncedSearch("AAP")
debouncedSearch("AAPL")


// function throttle(fn, delay) {
//     let lastExecuted = 0;

//     return function (...args) {
//         const now = Date.now();
//         if (now - lastExecuted >= delay) {
//             lastExecuted = Date.now()
//             return fn.apply(this, args)
//         }

//     };
// }


function Price() {

    type Prices = Record<string, number>;
    const [price, setPrice] = useState<Prices>({})
    const priceRef = useRef<Prices>({})

    // useEffect(()=>{
    //     priceRef.current = price
    // },[price])

    // useEffect(()=>{
    //     const i = setInterval(()=>
    //         console.log(priceRef.current)
    //     ,1000)
    //     return ()=>clearInterval(i)
    // }, [])

    useEffect(() => {
        const socket = new WebSocket("ws://localhost:8080");

        socket.onopen = () => {
            console.log("Connected");
        };

        socket.onmessage = (event) => {
            console.log(event.data)
            const jsonData = JSON.parse(event.data);
            const symbol = jsonData.symbol;
            const p = jsonData.price;
            priceRef.current[symbol] = p;
        }

        const i = setInterval(() => {
            const pending = priceRef.current
            priceRef.current = {}
            if (Object.keys(pending).length > 0) {
                setPrice(prev => ({
                    ...prev,
                    ...pending
                }));
            }

        }, 1000);


        socket.onerror = (error) => {
            console.error("WebSocket error:", error);
        };

        socket.onclose = () => {
            console.log("Disconnected");
            clearInterval(i);
            socket.close();
        };

        return () => {
            clearInterval(i)
            socket.close();
        }

    }, [])


    return (
        <div>
            {Object.entries(price).map(([symbol, value]) => (
                <div key={symbol}>
                    {symbol}: ${value.toFixed(2)}
                </div>
            ))}
        </div>
    )
}

export default Price
