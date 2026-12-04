import type { Security } from "./types";
import SecurityRow from "./SecurityRow";
import type { ColumnFilters } from "./App";
import {memo} from "react";

export type SecurityTableProps = {
    securities: Security[];
    sortColumn: keyof Security;
    sortDirection: "asc" | "desc";
    filterValue: string;
    columnFilter: ColumnFilters;
    onSortColumn: (column: keyof Security) => void;
    onFilterChange: (column: keyof Security, value: string) => void;
}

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

function SecurityTable(props: SecurityTableProps) {
    console.log("Security Table Rendering");

    let filteredSecurities = props.securities;

    const filterColumn: keyof Security = props.columnFilter.column;
    const filterValue: string = props.columnFilter.value;
    if (filterValue !== "") {
        filteredSecurities = filteredSecurities.filter(
            security => String(security[filterColumn]).toLowerCase().includes(filterValue)
        );
    }


    const sortedSecurities = [...filteredSecurities].sort(
        (a: Security, b: Security) => {
            const left = a[props.sortColumn];
            const right = b[props.sortColumn];
            const comparison =
                typeof left === "number" && typeof right === "number"
                    ? left - right
                    : String(left).localeCompare(String(right));

            return props.sortDirection === "asc" ? comparison : -comparison;
        }
    )

    return (
        <>
            <table>
                <thead>
                    <tr>
                        {
                            tableColumns.map(column =>
                                <th key={column.key}>
                                    <button type="button" onClick={() => props.onSortColumn(column.key)}>
                                        {column.label}
                                        {props.sortColumn === column.key
                                            ? props.sortDirection === "asc" ? " ↑" : " ↓"
                                            : " ↕"
                                        }
                                    </button>
                                    <input type="text"
                                        value={
                                            props.columnFilter.column === column.key
                                                ? props.columnFilter.value
                                                : ""
                                        }
                                        onChange={(event) => props.onFilterChange(column.key, event?.currentTarget.value)}
                                        placeholder=""
                                    >
                                    </input>
                                </th>
                            )
                        }
                    </tr>
                </thead>
                <tbody>
                    {sortedSecurities.map((security) => (
                        <SecurityRow
                            key={security.symbol}
                            security={security}
                        />
                    ))}
                </tbody>
            </table>
        </>
    );
}

export default memo(SecurityTable)