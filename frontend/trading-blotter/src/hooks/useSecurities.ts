import { useState, useEffect } from "react";

import type { Security } from "../types";

const securities3: Security[] = [
    { symbol: 'AAPL', bid: 194.2, ask: 195.2, quantity: 100, sector: 'Technology' },
    { symbol: 'MSFT', bid: 421.8, ask: 422.4, quantity: 80, sector: 'Technology' },
    { symbol: 'NVDA', bid: 128.5, ask: 129.1, quantity: 150, sector: 'Semiconductors' },
    { symbol: 'XOM', bid: 115.2, ask: 115.8, quantity: 200, sector: 'Energy' },
    { symbol: 'JPM', bid: 208.6, ask: 209.1, quantity: 90, sector: 'Financials' },
];


function fetchSecurities(): Promise<Security[]> {
    return new Promise((resolve) => {
        setTimeout((() => {
            resolve(securities3)
        }), 1000);
    })

}


export default function useSecurities() {
    const [securities, setSecurities] = useState<Security[]>([])
    const [loading, setLoading] = useState(false)
    const [error, setError] = useState<string|null>(null)

    useEffect(() => {
        let cancelled = false;
        async function loadingSecurities() {
            setLoading(true)
            setError(null)
            
            try {
                    const response = await fetchSecurities()
                    if(!cancelled) {
                        setSecurities(response)
                    }
            } catch (err) {
                if(!cancelled) {
                    console.log("Failed to retrive securities", err);
                    setError((err instanceof Error) ? err.message : "Failed to load Securities")
                }
            } finally {
                if(!cancelled)
                   setLoading(false) 
            }
        }

        loadingSecurities();
        return () => {
            cancelled = true;
        }
    },[]);


    return {securities, loading, error}

}

