import AggregateRow from "./AggregateRow"
import type { SectorSummary } from "./types"

import {memo} from "react";

type AggregateTableProps = {
    summary: SectorSummary[];
}

const tableColumns: {
    key: keyof SectorSummary;
    label: string;
}[] = [
        { key: "sector", label: "Sector" },
        { key: "totalQuantity", label: "Total quantity" },
        { key: "totalNotional", label: "Total notional" },

    ];

function AggregateTable(props: AggregateTableProps) {
  console.log("AggregateTable Rendering");
    const summary = props.summary
    return (
        <div>
            <table>
                <thead>
                    <tr>
                        {tableColumns.map((column) => (<th key={column.key}> {column.label} </th>))}
                    </tr>
                </thead>
                <tbody>
                    {summary.map((row) => (
                        <AggregateRow
                            key={row.sector} summary={row} />))
                    }
                </tbody>
            </table>
        </div>
    )
}

export default memo(AggregateTable)
