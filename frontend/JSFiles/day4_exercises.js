'use strict';

// Day 4 — JavaScript interview exercises

// 1. Debounce: execute after calls stop for `delay` milliseconds.
function debounce(fn, delay) {
  let timer;
  return function (...args) {
    clearTimeout(timer);
    timer = setTimeout(() => fn.apply(this, args), delay);
  };
}

// 2. Leading-edge throttle: execute at most once per `delay` milliseconds.
function throttle(fn, delay) {
  let lastExecuted = -Infinity;
  return function (...args) {
    const now = Date.now();
    if (now - lastExecuted >= delay) {
      lastExecuted = now;
      return fn.apply(this, args);
    }
  };
}

// 3. Event Emitter / Pub-Sub.
class EventEmitter {
  constructor() {
    this.events = new Map();
  }
  on(event, callback) {
    if (!this.events.has(event)) this.events.set(event, []);
    this.events.get(event).push(callback);
    return () => this.off(event, callback);
  }
  off(event, callback) {
    if (!this.events.has(event)) return;
    const remaining = this.events.get(event).filter(cb => cb !== callback);
    if (remaining.length) this.events.set(event, remaining);
    else this.events.delete(event);
  }
  emit(event, ...args) {
    for (const callback of [...(this.events.get(event) || [])]) {
      callback(...args);
    }
  }
}

// 4. Promise.all — input order is preserved.
function myPromiseAll(promises) {
  return new Promise((resolve, reject) => {
    const inputs = Array.from(promises);
    if (inputs.length === 0) return resolve([]);
    const results = new Array(inputs.length);
    let completed = 0;
    inputs.forEach((input, index) => {
      Promise.resolve(input).then(value => {
        results[index] = value;
        completed++;
        if (completed === inputs.length) resolve(results);
      }, reject);
    });
  });
}

// 5. Promise.race — first settlement (resolve or reject) wins.
function myPromiseRace(promises) {
  return new Promise((resolve, reject) => {
    for (const input of promises) Promise.resolve(input).then(resolve, reject);
  });
}

// 6. Promise.allSettled — never rejects because an input rejects.
function myPromiseAllSettled(promises) {
  return new Promise(resolve => {
    const inputs = Array.from(promises);
    if (inputs.length === 0) return resolve([]);
    const results = new Array(inputs.length);
    let completed = 0;
    inputs.forEach((input, index) => {
      Promise.resolve(input).then(
        value => { results[index] = { status: 'fulfilled', value }; },
        reason => { results[index] = { status: 'rejected', reason }; }
      ).finally(() => {
        completed++;
        if (completed === inputs.length) resolve(results);
      });
    });
  });
}

// 7. Concurrency limiter — tasks are functions returning promises.
// Uses the index + Promise.race approach from our exercise.
async function runWithConcurrency(tasks, limit) {
  if (!Number.isInteger(limit) || limit < 1) throw new RangeError('limit must be >= 1');
  const results = new Array(tasks.length);
  const running = []; // { index, promise }
  let nextIndex = 0;

  while (nextIndex < tasks.length || running.length > 0) {
    while (nextIndex < tasks.length && running.length < limit) {
      const index = nextIndex++;
      const promise = Promise.resolve()
        .then(() => tasks[index]())
        .then(
          value => ({ index, status: 'fulfilled', value }),
          reason => ({ index, status: 'rejected', reason })
        );
      running.push({ index, promise });
    }

    const finished = await Promise.race(running.map(item => item.promise));
    results[finished.index] = finished;
    const position = running.findIndex(item => item.index === finished.index);
    running.splice(position, 1);
  }
  return results;
}


let promise = new Promise();
const result = promise.then(val => val ).catch(err=> err) 
console.log(result)
// 8. Retry with exponential backoff: retries means additional attempts.
async function retryLoop(fn, retries) {
  for (let i = 0; i <= retries; i++) {
    try {
      return await fn();
    } catch (error) {
      if (i === retries) throw error;
      await new Promise(resolve => setTimeout(resolve, (2 ** i) * 1000));
    }
  }
}

// 9. Deep clone for primitives, arrays, and plain objects.
// Does not support cycles, Dates, Maps, Sets, or custom prototypes.
function deepClone(source) {
  if (source === null || typeof source !== 'object') return source;
  if (Array.isArray(source)) return source.map(deepClone);
  const copy = {};
  for (const [key, value] of Object.entries(source)) copy[key] = deepClone(value);
  return copy;
}

// 10. Memoize: JSON-serializable arguments only; synchronous pure functions.
function myMemoize(fn) {
  const cache = new Map();
  return function (...args) {
    const key = JSON.stringify(args);
    if (cache.has(key)) return cache.get(key);
    const result = fn.apply(this, args);
    cache.set(key, result);
    return result;
  };
}

// 11. Curry: supports one argument at a time or grouped arguments.
function curry(fn) {
  return function curried(...args) {
    if (args.length >= fn.length) return fn.apply(this, args);
    return function (...nextArgs) {
      return curried.apply(this, [...args, ...nextArgs]);
    };
  };
}

// 12. Simplified bind (not a full native bind polyfill: no `new` support).
function myBind(fn, context, ...boundArgs) {
  return function (...callArgs) {
    return fn.apply(context, [...boundArgs, ...callArgs]);
  };
}

// Examples (uncomment to run):
// const add = (a, b, c) => a + b + c;
// console.log(curry(add)(1)(2)(3)); // 6
// console.log(myMemoize((a, b) => a + b)(2, 3)); // 5
// console.log(myBind(function (x) { return this.base + x; }, { base: 10 })(5)); // 15

module.exports = {
  debounce, throttle, EventEmitter,
  myPromiseAll, myPromiseRace, myPromiseAllSettled,
  runWithConcurrency, retryLoop, deepClone, myMemoize, curry, myBind
};
