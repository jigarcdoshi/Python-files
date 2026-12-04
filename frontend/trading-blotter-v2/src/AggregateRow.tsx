import type { SectorSummary } from "./types";

type AggregateRowProps = {
    summary: SectorSummary;
};

export default function AggregateRow(props: AggregateRowProps) {
    const summary = props.summary;
    return (
        <tr>
            <td> {summary.sector} </td>
            <td> {summary.totalQuantity} </td>
            <td> {summary.totalNotional} </td>
        </tr>
    );
}
