const runner: any = TaskRunner();

function TaskRunner() {

    let final: Array<() => void | Promise<void>> = [];
    return {
        add: function (fn: any) {
            final.push(fn)
            return this
        },
        wait: function (ms: number) {
            final.push(() => new Promise<void>(resolve => setTimeout(resolve, ms)))
            return this
        },
        run: async function () {
            for (const task of final) {
                await task()
            }
        }
    }
}

// runner
//   .add(() => console.log("A"))
//   .wait(1000)
//   .add(() => console.log("B"))
//   .wait(1000)
//   .add(() => console.log("C"))
//   .run();


function StringBuilder(data: string) {

    let finalData: string = data
    return {

        append(newData: string) {
            return StringBuilder(finalData.concat(newData));

        },
        uppercase() {
            return StringBuilder(finalData.toUpperCase())
        },
        replace(s: string, t: string) {
            return StringBuilder(finalData.replace(s, t))

        },
        build() {
            return finalData
        }

    }

}


const result1 = StringBuilder("hello")
    .append(" world")
    .uppercase()
    .replace("WORLD", "TYPESCRIPT")
    .build();

console.log(result1);
// "HELLO TYPESCRIPT"

const original1 = StringBuilder("Hello");

const modified = original1.append(" World");

console.log(original1.build()); // "Hello World"
console.log(modified.build()); // "Hello World"

console.log("---------------------------------------")
const base1 = StringBuilder("hello");

const a1 = base1.append(" world");
const b1 = base1.uppercase();

console.log(base1.build()); // "hello"
console.log(a1.build());    // "hello world"
console.log(b1.build());    // "HELLO"


const users = [
    { name: "Alice", age: 30 },
    { name: "Bob", age: 20 },
    { name: "Charlie", age: 35 }
];


function QueryBuilder<T>(data: T[]) {
    let finalData: T[] = data;
    let finalArray = new Array<() => void>()
    return {
        filter(condition: (item: T) => boolean) {
            const fn = () => {
                finalData = finalData.filter(condition)
            }
            finalArray.push(fn)

            return this
        },
        sortBy(column: keyof T, direction: "asc" | "desc") {

            function fn() {
                finalData = finalData.sort((a, b) => {
                    const left = a[column];
                    const right = b[column];
                    const comparison =
                        (typeof left === "number" && typeof right === "number")
                            ? left - right
                            : String(left).localeCompare(String(right))
                    return direction === "asc" ? comparison : -comparison
                })
            }
            finalArray.push(fn)
            return this
        },
        limit(num: number) {
            function fn() {
                finalData = finalData.slice(0, num)
            }
            finalArray.push(fn)
            return this
        },
        execute() {
            let finalData = [...data]
            for (const task of finalArray) {
                task()
            }
            return [...finalData]
        }
    }
}

const result3 = QueryBuilder(users)
    .filter(user => user.age >= 25)
    .sortBy("age", "desc")
    .limit(1)
    .execute();

console.log(result3);
// [{ name: "Charlie", age: 35 }]

type TaskFn = {
    task: () => void | Promise<void>;
    retries: number;
}

function AsyncTaskRunner() {
    let finalArray: TaskFn[] = []
    return {
        add(fn: () => void | Promise<void>) {
            const taskFnObj: TaskFn = {
                task: fn,
                retries: 0 // 0 means just run once no retry required
            }
            finalArray.push(taskFnObj)
            return this
        },
        wait(ms: number) {
            function fn(): Promise<void> {
                return new Promise<void>(resolve => setTimeout(resolve, ms))
            }
            const taskFn = {
                task: fn,
                retries: 0
            }
            finalArray.push(taskFn)
            return this;
        },
        retry(num: number) {
            const taskFn = finalArray.pop()
            if (taskFn) {
                taskFn.retries = num
                finalArray.push(taskFn)
            }
            return this

        },
        async run() {
            for (const taskObj of finalArray) {
                let { task, retries } = taskObj;
                while (retries >= 0) {
                    try{
                        await task();
                        break;
                    } catch(error) {
                        if (retries == 0) {
                            throw error;
                        } 
                        else {
                            retries  -= 1
                        } 
                }
            }
        }

    }
    }
}

// AsyncTaskRunner().add()

const users2 = [
  { id: 1, name: "Alice", age: 30 },
  { id: 2, name: "Bob", age: 25 }
];

function pluck<T, K extends keyof T>(items:T[], key:K):T[K][] { 
    let result:T[K][] =[] 
    for(const t of items) { 
        result.push(t[key])
    }
    return result
}

const names = pluck(users2, "name");
// ["Alice", "Bob"]
console.log(names)
const ages = pluck(users2, "age");
// [30, 25]
console.log(ages)

// const emails = pluck(users2, "email");
// Should produce a TypeScript error

type User = {
  id: number;
  name: string;
  email: string;
  age: number;
};

type UserUpdate = Partial<User>;
// type UserUpdate = {
//   id?: number;
//   name?: string;
//   email?: string;
//   age?: number;
// };


// 2. Only id and name
type UserPreview = Pick <User, "id" | "name">
// type UserPreview = {
//   id: number;
//   name: string;
// };


// 3. Everything except email
type PublicUser = Omit<User, "email">
// type UserPreview = {
//   id: number;
//   name: string;
//   age :
// };


// function curry(fn) {
//   return function curried(...args) {
//     if (args.length >= fn.length) 
//         return fn.apply(this, args);
//     return function (...nextArgs) {
//       return curried.apply(this, [...args, ...nextArgs]);
//     };
//   };
// }

function hello(){ 
    console.log("print Hello");
}

const debouncedHello = debounce2(hello, 300)

function debounce2(fn:()=>void, delay:number){ 
    let timer:number; 

    return function(args:any[]) {
        if(timer !== undefined)
            clearTimeout(timer);
        timer = setTimeout(() => fn(args), delay)
    }

}

function sum(a: number) {
    let totalSum = a;

    function next(b?: number) {
        if (b === undefined) {
            return totalSum;
        }

        totalSum += b;

        return next;
    }

    return next;
}

// console.log(sum(2)(3)(4));    // 9
// console.log(sum(10)(20)(30)); // 60
// console.log(sum(1)(1)(1));    // 3


