import { useState, useMemo } from 'react'

const tableColumns = [
    { key: 'security', label: 'Security' },
    { key: 'company', label: 'Company' },
    { key: 'price', label: 'Price' },
]

type Security = { 
    security:string;
    company:string;
    price:number;
}

const initialSecurities:Security[] = [
    { security: 'AAPL', company: 'Apple', price: 271.40 },
    { security: 'AMD', company: 'AMD', price: 213.90 },
    { security: 'AMZN', company: 'Amazon', price: 226.30 },
    { security: 'GOOGL', company: 'Alphabet', price: 291.80 },
    { security: 'META', company: 'Meta', price: 614.70 },
    { security: 'MSFT', company: 'Microsoft', price: 512.20 },
    { security: 'NVDA', company: 'NVIDIA', price: 187.60 },
    { security: 'TSLA', company: 'Tesla', price: 395.20 },
]

function Securities() {

    const securities = initialSecurities;
    const [rows, setRows] = useState(3)
    const [sortColumn, setSortColumn] = useState<keyof Security>("security")
    const [sortDirection, setSortDirection] = useState<"asc" | "desc">("asc")
    const [currentPage, setCurrentPage] = useState(1)
    const [searchString, setSearchString] = useState("")
    const totalPages = Math.ceil(securities.length / rows)

    let startIndex = (currentPage - 1) * rows;
    
    let filteredSecurities = useMemo( ()=> {
        if (searchString !== "")
            return securities.filter( (security:Security) => security.security.includes(searchString)) 
        else {
            return securities
        }
    }, [searchString, securities])
    

    let sortedSecurities = useMemo ( () => [...filteredSecurities].sort((a:Security, b:Security) => {
            const left = a[sortColumn];
            const right = b[sortColumn];
            const comparison =
                (typeof left === "number" && typeof right === "number")
                    ? left - right
                    : String(left).localeCompare(String(right))
            return sortDirection === "asc" ? comparison : -comparison
        }), [sortColumn, sortDirection, filteredSecurities] )


    let slicedSecurities = useMemo(
        () => sortedSecurities.slice(startIndex, startIndex + rows),
        [sortedSecurities, startIndex, rows])

    
    function nextHandler() {
        setCurrentPage(prev => Math.min(prev + 1, totalPages))

    }
    function previousHandler() {
        setCurrentPage(prev => Math.max(prev - 1, 1))
    }

    return (
        <div>
            <input
                type="text"
                placeholder="search Securities ..."
                value={searchString}
                onChange={(event) => {
                    setSearchString(event.currentTarget.value)
                    setCurrentPage(1)
                }}
            />
            <label> Sort by Column </label>
            <select
                id="sortColumnr"
                name="sortColumn"
                value={sortColumn}
                onChange={(event) => setSortColumn(event.currentTarget.value as keyof Security)} >
                {tableColumns.map(column =>
                    <option key={column.key} value={column.key}>
                        {column.label}
                    </option>)}
            </select>
            <button onClick={() => setSortDirection(prev => prev === "asc" ? "desc" : "asc")}>
                {sortDirection}
            </button>
            <table>
                <thead>
                    <tr>
                        {
                            tableColumns.map(column =>
                                <th key={column.key}>{column.label}</th>)
                        }
                    </tr>
                </thead>
                <tbody>
                    {slicedSecurities.map(security => (
                        <tr key={security.security}>
                            <td>{security.security}</td>
                            <td>{security.company}</td>
                            <td>{security.price}</td>
                        </tr>
                    ))}
                </tbody>
            </table>
            <label>Rows</label>
            <select
                id="rowsSelector"
                name="rowsSelector"
                value={rows}
                onChange={(event) => {
                    setRows(parseInt(event.currentTarget.value))
                    setCurrentPage(1)
                }} >
                <option value={3}>3</option>
                <option value={5}>5</option>
                Rows
            </select>
            <button onClick={() => previousHandler()}> left </button>
            <label> {currentPage.toString() + "/" + totalPages.toString()} </label>
            <button onClick={() => nextHandler()}> right </button>
        </div>
    )
}

export default Securities
