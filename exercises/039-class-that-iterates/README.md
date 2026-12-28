# `039` Class that iterates

## 📝 Instructions:

1. Define a class called `DivisibleBySevenIterator` that receives a number `n` when it is created.

2. Add a method called `generate_divisible_by_seven()`. It must be a generator function that iterates the numbers divisible by 7 between `0` and `n` (inclusive).

3. Create an instance of your class, and print the numbers with a `for` loop.

## 📎 Example input:

```py
for number in DivisibleBySevenIterator(21).generate_divisible_by_seven():
    print(number)
```

## 📎 Example output:

```py
0
7
14
21
```

## 💡 Hints:

+ Read about generator functions and `yield`: https://sentry.io/answers/python-yield-keyword/

+ You must use `yield` in your solution.
