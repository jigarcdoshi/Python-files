import type { Security } from './types';
import SecurityRow from './SecurityRow';
import { useMemo } from 'react';

const tableColumns: {
    key: keyof Security;
    label: string;
}[] = [
        { key: "symbol", label: "Security" },
        { key: "bid", label: "Bid" },
        { key: "ask", label: "Ask" },
        { key: "quantity", label: "Quantity" },
        { key: "sector", label: "Sector" }
    ];

type SecurityTableProps = {
    securities: Security[];
    sortColumn: keyof Security;
    sortDirection: "asc" | "desc";
    filterColumn: keyof Security;
    filterValue: string;
    onSortColumn: (column: keyof Security) => void;
    onFilterColumn: (column: keyof Security, value: string) => void
}
function SecurityTable(props: SecurityTableProps) {
    const securities = props.securities;
    const filteredSecurities = useMemo(() => {
        const column = props.filterColumn;
        const value = props.filterValue;
        return [...securities].filter((security) => String(security[column]).toLowerCase().includes(value.toLowerCase()))
    }, [props.securities, props.filterColumn, props.filterValue]
    )



    const sortedSecurities = useMemo(() => {
        return [...filteredSecurities].sort(
            (a: Security, b: Security) => {
                const left = a[props.sortColumn];
                const right = b[props.sortColumn];
                const comparison =
                    (typeof left === "number" && typeof right === "number")
                        ? left - right
                        : String(left).localeCompare(String(right))
                return props.sortDirection === "asc" ? comparison : -comparison
            })
    },
        [filteredSecurities, props.sortColumn, props.sortDirection]
    )

    return (
        <>
            <table>
                <thead>
                    <tr>
                        {tableColumns.map(column => (
                            <th key={column.key}>
                                <button onClick={() =>
                                    props.onSortColumn(column.key)}>
                                    {column.label}
                                    {props.sortColumn === column.key
                                        ? props.sortDirection === "asc" ? " ↑" : " ↓"
                                        : " ↕"
                                    }
                                </button>
                                <input type="text"
                                    onChange={(event)=>
                                        props.onFilterColumn(column.key, event.currentTarget.value)
                                    }
                                    placeholder=""
                                    value={ 
                                        props.filterColumn === column.key
                                        ? props.filterValue
                                        : ""}
                                />

                            </th>
                        ))}
                    </tr>
                </thead>
                <tbody>
                    {sortedSecurities.map(security => (
                        <SecurityRow key={security.symbol} security={security} />
                    ))
                    }
                </tbody>
            </table>
        </>
    )
}

export default SecurityTable
