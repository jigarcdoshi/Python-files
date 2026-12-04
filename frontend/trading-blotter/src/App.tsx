import './App.css'
import type { Security } from './types';
import SecurityTable from './SecurityTable';
import { useState, useEffect, useMemo } from "react";
import AggregateTable from './AggregateTable';
import type {SectorSummary}  from './types';
import useSecurities from './hooks/useSecurities';


const securities2: Security[] = [
  { symbol: 'AAPL', bid: 194.2, ask: 195.2, quantity: 100, sector: 'Technology' },
  { symbol: 'MSFT', bid: 421.8, ask: 422.4, quantity: 80, sector: 'Technology' },
  { symbol: 'NVDA', bid: 128.5, ask: 129.1, quantity: 150, sector: 'Semiconductors' },
  { symbol: 'XOM', bid: 115.2, ask: 115.8, quantity: 200, sector: 'Energy' },
  { symbol: 'JPM', bid: 208.6, ask: 209.1, quantity: 90, sector: 'Financials' },
];

type SortConfig = {
  column: keyof Security;
  direction: "asc" | "desc"
}

type ApiUser = {
  id: number;
  name: string;
  email: string;
};

export type ColumnFilters = {
  column: keyof Security;
  value: string;
}

async function fetchUsers(): Promise<ApiUser[]> {
  const response = await fetch("https://jsonplaceholder.typicode.com/users")
  if (!response.ok) {
    throw new Error(`HTTP error: ${response.status}`);
  }
  const data: ApiUser[] = await response.json()
  return data
}

async function fetchSecurities2(): Promise<Security[]> {
  const users: ApiUser[] = await fetchUsers();

  return users.map((user) => ({
    symbol: `SEC${user.id}`,
    bid: 100 + user.id,
    ask: 100.5 + user.id,
    quantity: user.id * 10,
    sector: user.name
  })
  );

}

function fetchSecurities(): Promise<Security[]> {
  return new Promise(resolve => {
    setTimeout(() => {
      resolve([
        { symbol: 'AAPL', bid: 194.2, ask: 195.2, quantity: 100, sector: 'Technology' },
        { symbol: 'MSFT', bid: 421.8, ask: 422.4, quantity: 80, sector: 'Technology' },
        { symbol: 'NVDA', bid: 128.5, ask: 129.1, quantity: 150, sector: 'Semiconductors' },
        { symbol: 'XOM', bid: 115.2, ask: 115.8, quantity: 200, sector: 'Energy' },
        { symbol: 'JPM', bid: 208.6, ask: 209.1, quantity: 90, sector: 'Financials' },
      ]);
    }, 1500);
  });
}

function getAggregateSummary(securities:Security[]) { 

        console.log(securities);
        // const aggregateSecurities: SectorSummary[] = []
        const sector_map = new Map<string, SectorSummary>();
    
    
        for (const security of securities) {
            console.log(security)
            const sector = security.sector;
            const current = sector_map.get(sector) ?? {
                sector,
                totalQuantity: 0,
                totalNotional: 0
            }
    
            current.totalQuantity += security.quantity;
            current.totalNotional += ((security.bid + security.ask) / 2) * (security.quantity)
    
            sector_map.set(sector, current)
        }
    
        return Array.from(sector_map.values()) as SectorSummary[]
  }

function App() {

  console.log("App Rendering");

  // const [securities, setSecurities] = useState<Security[]>([])

  const {securities, loading, error} = useSecurities();

  const [sortCriteria, setSortCriteria] = useState<SortConfig>({
    column: "quantity",
    direction: "asc"
  })

  const [filterValue, setFilterValue] = useState<string>("")

  const [columnFilters, setColumnFilters] = useState<ColumnFilters>({
    column: "symbol",
    value: ""
  });

  // const [loading, setLoading] = useState(false);
  // const [error, setError] = useState<string | null>(null);

  // useEffect(() => {
  //   let cancelled = false;
  //   console.log("in effect ");
  //   async function loadingSecurities() {
  //     setLoading(true)
  //     setError(null);
  //     try {
  //       const data = await fetchSecurities();
  //       if (!cancelled) {
  //         setSecurities((prev) =>
  //           [...prev].concat(data))
  //       }
  //     } catch (err) {
  //       if (!cancelled) {
  //         setError((err instanceof Error) ? err.message : "Failed to load Securities")
  //       }
  //     } finally {
  //       if (!cancelled)
  //         setLoading(false)
  //     }
  //   }

  //   loadingSecurities();

  //   return () => {
  //     cancelled = true;
  //   }

  // }, [])



  /*function updateSortColumn(event:React.ChangeEvent<HTMLSelectElement>) { 
    const column = event.currentTarget.value as SortConfig["column"]
    setSortCriteria((prev) => ({ ...prev, column }))
    
  }*/


  function handleFilterChange(column: keyof Security, value: string) {
    setColumnFilters((prev) => {
      return {
        ...prev,
        column,
        value
      }
    })
  }


  function handleSortColumn(column: keyof Security) {
    console.log(column);
    setSortCriteria((prev) => {
      return {
        column,
        direction: prev.column === column &&
          prev.direction === "asc"
          ? "desc"
          : "asc"
      }
    })
  }

  /*function buttonClickedHandler() {
    console.log("CLICKED")
    setSortCriteria( (prev) =>  {
      return {
          ...prev,
          direction : (prev.direction === "asc") ? "desc" : "asc"
        }
      })
  }*/

  

  const summary = useMemo( ()=> getAggregateSummary(securities), [securities])


  return (
    <div>
      <h1>Trading Blotter</h1>
      {loading && <p>Loading Securities...</p>}
      {error && <p>Error Loading Securities</p>}
      {/*<p>Current direction: {sortCriteria.direction}</p>
        <label htmlFor="sort-column">Sort by</label>
         <select
          id="sort-column"
          value={sortCriteria.column}
          onChange={updateSortColumn}
        > 
          {sortColumns.map((column) => (
            <option key={column.value} value={column.value}>
              {column.label}
            </option>
          ))}
        </select>
        <button onClick={buttonClickedHandler}>
            Toggle Sort 
        </button>
        */}
      <label htmlFor="security-filter">Filter by symbol or sector</label>
      <input
        id="security-filter"
        type="text"
        value={filterValue}
        onChange={(event) => setFilterValue(event.currentTarget.value)}
        placeholder="e.g. AAPL or Technology"
      />

      <SecurityTable
        securities={securities}
        sortColumn={sortCriteria.column}
        sortDirection={sortCriteria.direction}
        filterValue={filterValue}
        onSortColumn={handleSortColumn}
        onFilterChange={handleFilterChange}
        columnFilter={columnFilters}
      />
      <h1>Aggregate Table</h1>
      <AggregateTable summary={summary}/>
    </div>
  )

}

export default App
