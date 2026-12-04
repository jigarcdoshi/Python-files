import type { Security } from "./types";

type SecurityRowProps = {
    security: Security;
};

export default function SecurityRow(props: SecurityRowProps) {
    const security = props.security;
    return (
        <tr>
            <td> {security.symbol} </td>
            <td> {security.bid} </td>
            <td> {security.ask} </td>
            <td> {security.quantity} </td>
            <td> {security.sector} </td>
        </tr>
    );
}
