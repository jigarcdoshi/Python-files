function FunctionClick() {

    const clickHandler = () => {
        return console.log("HI!!!")
    }
    return (
        <div>
            <button onClick={clickHandler}> Click </button>
        </div>
    )
}

export default FunctionClick