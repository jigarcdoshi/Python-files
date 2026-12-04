import React from 'react'
import { useState, useEffect, useMemo } from "react";
// @ts-ignore CSS modules are not declared in this TypeScript setup.
import './App.css'
import type { Todo } from "./types";
import type { User } from "./types";

const tableColumns = [
    { "key": "id", "label": "ID" },
    { "key": "task", "label": "Task" },
    { "key": "completed", "label": "Completed" },
    { "key": "delete", "label": "Delete" },
]

const todoList: Todo[] = [
    { id: "1", text: "Review project requirements", completed: false },
    { id: "2", text: "Set up the development environment", completed: true },
    { id: "3", text: "Build the todo list interface", completed: false },
    { id: "4", text: "Learn React", completed: false },
    { id: "5", text: "Learn React hooks", completed: false },
    { id: "6", text: "Learn React state management", completed: true },
    { id: "7", text: "Learn Redux", completed: false },
]

function fetchTodos(): Promise<Todo[]> {
    return new Promise((resolve) => {
        setTimeout(() => {
            resolve(todoList)
        }, 100)
    })
}

function debounce(fn: any, ms: any) {
    let timer: any;
    return function (this: any, ...args: any[]) {
        clearTimeout(timer);
        timer = setTimeout(() => fn.apply(this, args), ms)
    }
}

const user:User = {
    id: "124",
    name: "Jigar"
}
console.log(user);
function TodoApp() {

    const [todos, setTodos] = useState<Todo[]>([]);
    const [task, setTask] = useState<string>("");
    const [loading, setLoading] = useState(false)
    const [error, setError] = useState<string | null>(null)
    const [filter, setFilter] = useState<"All" | "Completed" | "Active">("All")

    const [autoComplete, setAutoComplete] = useState<string>("")
    const [debouncedSearch, setDebouncedSearch] = useState<string>("")

    const [filteredId, setFilteredId] = useState<string>("")


    const debounceUpdateSearch = useMemo(() =>
        debounce((text: string) => { setDebouncedSearch(text) }, 1000)
        , []);

    const visibleTodos = useMemo(() => {
        if (filteredId !== "") {
            return todos.filter(todo => todo.id === filteredId)
        }
        return todos.filter(todo => {
            if (filter === "All") return true;
            if (filter === "Completed") return todo.completed;
            return !todo.completed;
        });

    }, [todos, filter, filteredId]);

    const autoCompleteTodos = useMemo(() => {
        if (!debouncedSearch.trim()) return [];

        return todos
            .filter(todo =>
                todo.text.toLowerCase().includes(debouncedSearch.trim().toLowerCase())
            )
            .slice(0, 5);
    }, [debouncedSearch, todos])


    useEffect(() => {
        let cancelled = false;

        async function loadTodos() {
            setLoading(true);
            setError(null)
            try {
                const result = await fetchTodos();
                if (!cancelled) {
                    result.forEach(todo => {
                        console.log(JSON.stringify(todo));
                    })
                    setTodos(result);
                    setLoading(false)
                }
            } catch (err) {
                if (!cancelled) {
                    setError("Error getting todo list");
                }
            } finally {
                if (!cancelled) {
                    setLoading(false);
                }
            }

        }

        loadTodos()

        return () => {
            cancelled = true
        }
    }, [])

    function addTaskClickHandler() {
        const text = task;
        const id = crypto.randomUUID();
        const completed = false;
        setTodos([...todos, { id, text, completed }])
        setTask("")
    }

    function deleteTaskHandler(id: string) {
        setTodos(prev => prev.filter(todo => todo.id !== id))
    }

    function statusToggleHandler(id: string) {
        setTodos(prev => prev.map(todo => {
            if (todo.id === id) {
                return {
                    ...todo,
                    completed: !todo.completed
                }
            }
            return todo
        }))
    }

    function statusFilterChangeHandler(value: "All" | "Completed" | "Active") {
        setFilter(value);
    }

    function autoCompleteTextHandler(text: string) {
        setAutoComplete(text)
        setFilteredId("")
        debounceUpdateSearch(text)
    }

    return (
        <>
            <div>
                <label htmlFor="autocomplete"> AutoComplete </label>
                <input
                    key="autocomplete"
                    type="text"
                    placeholder='Search task...'
                    value={autoComplete}
                    onChange={(event) => {
                        autoCompleteTextHandler(event.currentTarget.value)
                    }} />
                {autoComplete !== "" && filteredId === "" && (
                    <ul>
                        {autoCompleteTodos.map(todo => (
                            <li key={todo.id}>
                                {todo.text + "       "}
                                <button onClick={() => {
                                    setFilteredId(todo.id)
                                    setAutoComplete(todo.text)
                                }}>Search</button>
                            </li>
                        ))}
                    </ul>
                )}
                <label htmlFor="new-task-text-entry">New Task </label>
                <input
                    key="new-task-text-entry"
                    type="text"
                    placeholder='Add new task'
                    value={task}
                    onChange={(event) => setTask(event.currentTarget.value)} />
                <button onClick={addTaskClickHandler}>Add Task</button>
                <label htmlFor="status-filter">Filter Status</label>
                <select id="status-filter" value={filter}
                    onChange={(event: any) => {
                        statusFilterChangeHandler(event.currentTarget.value)
                    }}>
                    <option value="All">All</option>
                    <option value="Active">Active</option>
                    <option value="Completed">Completed</option>

                    Filter Status
                </select>
                {loading && <p>Loading securities...</p>}
                {error && <p role="alert">{error}</p>}
            </div>

            <div>
                <table>
                    <thead>
                        <tr>
                            {tableColumns.map(column =>
                                <th key={column.key}>{column.label}</th>
                            )}
                        </tr>
                    </thead>
                    <tbody>
                        {
                            visibleTodos.map(todo => {
                                return (<tr key={todo.id}>
                                    <td>{todo.id}</td>
                                    <td>{todo.text}</td>
                                    <td>
                                        <button onClick={() => statusToggleHandler(todo.id)}>
                                            {todo.completed ? "Completed" : "In progress"}
                                        </button>
                                    </td>
                                    <td>
                                        <button onClick={
                                            () => { deleteTaskHandler(todo.id) }}>
                                            Delete
                                        </button>
                                    </td>
                                </tr>
                                )
                            })
                        }
                    </tbody>
                </table>
            </div>
        </>
    )
}

export default TodoApp
