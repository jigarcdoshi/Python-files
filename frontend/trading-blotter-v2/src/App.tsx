import './App.css'
import useSecurities from "../src/hooks/useSecurities";
import SecurityTable from './SecurityTable';
import { useReducer, useMemo } from 'react';
import type { Security, SectorSummary } from './types';
import AggregateTable from './AggregateTable';
import Price from "./Price";

type TableState = {
  sortColumn: keyof Security;
  sortDirection: "asc" | "desc";
  filterColumn: keyof Security;
  filterValue: string;
}

type TableAction =
  | { type: "SORT_COLUMN"; column: keyof Security }
  | { type: "SET_FILTER_COLUMN"; column: keyof Security }
  | { type: "SET_FILTER_TEXT"; value: string }
  | { type: "RESET" };


const initialTableState: TableState = {
  sortColumn: "symbol",
  sortDirection: "asc",
  filterColumn: "symbol",
  filterValue: ""
}

function tableReducer(
  state: TableState,
  action: TableAction
): TableState {

  switch (action.type) {
    case 'SORT_COLUMN': {
      const direction = state.sortColumn === action.column
        ? (state.sortDirection === "asc" ? "desc" : "asc")
        : "asc"
      return { 
        ...state, 
        sortColumn: action.column, 
        sortDirection: direction
      }
    }
    case 'SET_FILTER_COLUMN':
      return { 
        ...state, 
        filterColumn: action.column, 
      }
    case 'SET_FILTER_TEXT':
      return { 
        ...state, 
        filterValue: action.value,
      }
    case 'RESET':
      return initialTableState

  }
}

function getAggregateSummary(securities:Security[]){ 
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
  const { securities, loading, error } = useSecurities()

  const [tableState, dispatch] = useReducer(tableReducer, initialTableState)

  function handleSortColumn(column: keyof Security) {
    dispatch({ 
      type: "SORT_COLUMN", 
      column: column 
    })
  }

  const summary = useMemo((()=>getAggregateSummary(securities)),[securities])

  function handleFilterColumn(column:keyof Security, value:string) {
    dispatch({ type: "SET_FILTER_COLUMN", column })
    dispatch({ type: "SET_FILTER_TEXT", value: value })
  }

  return (
    <>
      <h1>Trading Blotter</h1>
      <Price />
      {loading && <p>Loading securities...</p>}
      {error && <p role="alert">{error}</p>}
      <SecurityTable
        securities={securities}
        sortColumn={tableState.sortColumn}
        sortDirection={tableState.sortDirection}
        filterColumn={tableState.filterColumn}
        filterValue={tableState.filterValue}
        onSortColumn={handleSortColumn}
        onFilterColumn={handleFilterColumn}
      />
      <AggregateTable summary={summary}/>
      
    </>
  )
}

export default App
