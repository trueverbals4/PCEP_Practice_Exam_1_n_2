# Exam H - Answer Key and Solutions

Hoodtronics LLC — Indianapolis, IN

Pass mark: 70 percent. Multi-select questions are scored all-or-nothing.

Study more with the Python Institute's courses and practice tests on Edube: https://edube.org/

## Quick key

| Q | Answer |
|---|---|
| 1 | C |
| 2 | B |
| 3 | A, B |
| 4 | D |
| 5 | A |
| 6 | B |
| 7 | B |
| 8 | B |
| 9 | D |
| 10 | B |
| 11 | A |
| 12 | C, D |
| 13 | D |
| 14 | C |
| 15 | A |
| 16 | C |
| 17 | A |
| 18 | A |
| 19 | C |
| 20 | D |
| 21 | B |
| 22 | A, C |
| 23 | C |
| 24 | B |
| 25 | D |
| 26 | A |
| 27 | B |
| 28 | C |
| 29 | A |
| 30 | D |
| 31 | B |
| 32 | C, D |
| 33 | D |
| 34 | D |
| 35 | B |

## Solutions

### Question 1 (Block 1)

What is the output of the following code?

```python
print("go", end="")
print("!", "?", sep="")
```

- A. `go ! ?`
- B. `go!?.`
- C. `go!?` **(correct)**
- D. `go !?`

**Solution:** The first print ends with an empty string, so nothing separates it from the next. The second print joins ! and ? with an empty separator.

### Question 2 (Block 1)

What is the output if the user enters two lines containing `5` and `7` respectively?

```python
a = input()
b = input()
print(a + b, int(a) * int(b), a < b)
```

- A. `12 35 True`
- B. `57 35 True` **(correct)**
- C. `57 12 True`
- D. `57 35 False`

**Solution:** Adding the two strings joins them, giving 57. `int()` makes numbers, so the product is 35. Strings compare by character, and "5" comes before "7".

### Question 3 (Block 1)

Which of the following variable names are illegal? (Select two answers)

- A. `user name` **(correct)**
- B. `None` **(correct)**
- C. `n2`
- D. `_ok`

**Solution:** A name cannot contain a space, and `None` is a reserved word. `_ok` and `n2` are legal.

### Question 4 (Block 1)

What is the output of the following code?

```python
print(2 ** 4 // 3 % 4, 10 - 3 - 2, 2 * 3 ** 2)
```

- A. `1 5 36`
- B. `5 5 18`
- C. `1 9 18`
- D. `1 5 18` **(correct)**

**Solution:** In the first, 2 ** 4 is 16, then 16 // 3 is 5, then 5 % 4 is 1. Subtraction runs from the left, so 10 - 3 - 2 is 5. Power comes first, so 2 * 3 ** 2 is 18.

### Question 5 (Block 1)

What is the output of the following code?

```python
x = 10
y = 3
print(x // y, x % y, x // y * y + x % y == x)
```

- A. `3 1 True` **(correct)**
- B. `3 3 True`
- C. `3 1 False`
- D. `3.0 1 True`

**Solution:** 10 // 3 is 3 and 10 % 3 is 1. The last test checks 3 * 3 + 1 == 10, which is True.

### Question 6 (Block 1)

What is the output of the following code?

```python
print(10 > 5, 10 > 5 and 5 > 10, 10 > 5 or 5 > 10, not 10 > 5)
```

- A. `True False False False`
- B. `True False True False` **(correct)**
- C. `True True True False`
- D. `False False True False`

**Solution:** 10 > 5 is True. The `and` needs both sides true, and 5 > 10 is false. The `or` needs only one, so it is True. `not` turns True into False.

### Question 7 (Block 2)

What is the output of the following code?

```python
for i in range(1, 6, 2):
    print(i, end=" ")
```

- A. `1 2 3 4 5`
- B. `1 3 5` **(correct)**
- C. `1 3 5 7`
- D. `3 5`

**Solution:** range(1, 6, 2) starts at 1 and adds 2 each time. It gives 1, 3 and 5.

### Question 8 (Block 2)

What is the output of the following code?

```python
x = 5
while x > 0:
    x -= 2
print(x)
```

- A. `0`
- B. `-1` **(correct)**
- C. `-2`
- D. `1`

**Solution:** x goes 5, 3, 1, then -1. At 1 the test `x > 0` is still true, so one more step gives -1.

### Question 9 (Block 2)

What is the output of the following code?

```python
for ch in "abc":
    print(ch.upper(), end="")
```

- A. `abc`
- B. `A B C`
- C. `CBA`
- D. `ABC` **(correct)**

**Solution:** A `for` loop can walk through the characters of a string. Each one is turned to upper case, and `end` is empty.

### Question 10 (Block 2)

What is the output of the following code?

```python
for i in range(1, 4):
    for j in range(1, 4):
        if (i + j) % 3 == 0:
            print(i, j, end=" ")
```

- A. `1 2 2 1`
- B. `1 2 2 1 3 3` **(correct)**
- C. `3 3`
- D. `1 2 3 3`

**Solution:** A pair prints when i + j is a multiple of 3. That happens for 1 and 2, for 2 and 1, and for 3 and 3.

### Question 11 (Block 2)

What is the output of the following code?

```python
n = 8
if n > 5:
    print("big")
elif n > 7:
    print("huge")
else:
    print("small")
```

- A. `big` **(correct)**
- B. `huge`
- C. `big huge`
- D. `small`

**Solution:** 8 is greater than 5, so the first branch runs. In an `if` and `elif` chain, only the first true branch runs.

### Question 12 (Block 2)

Which of the following statements about `while` are true? (Select two answers)

- A. `The body always runs at least once.`
- B. `A `while` loop needs `break` to end.`
- C. `The condition is checked before each pass.` **(correct)**
- D. `The `else` block runs when the condition becomes false.` **(correct)**

**Solution:** If the condition is false at the start, the body never runs. A loop can also end when its condition becomes false.

### Question 13 (Block 2)

What is the output of the following code?

```python
i = 0
while i < 10:
    i += 1
    if i % 2:
        continue
    if i > 6:
        break
    print(i, end=" ")
```

- A. `2 4 6 8`
- B. `1 3 5`
- C. `2 4`
- D. `2 4 6` **(correct)**

**Solution:** i is raised first. `continue` skips the odd values. At 8, the test `i > 6` is true, so `break` ends the loop. The values 2, 4 and 6 print.

### Question 14 (Block 2)

What is the output of the following code?

```python
for n in range(2, 6):
    if n * n > 20:
        break
else:
    print("none")
print(n)
```

- A. `none 5`
- B. `4`
- C. `5` **(correct)**
- D. `none 6`

**Solution:** The squares of 2, 3 and 4 are 4, 9 and 16, which are all below 21. At 5, the square is 25, so `break` runs. The `else` is skipped, and n stays 5.

### Question 15 (Block 2)

What is the output of the following code?

```python
total = 0
for i in range(3):
    for j in range(i, 3):
        total += i * j
print(total)
```

- A. `7` **(correct)**
- B. `6`
- C. `9`
- D. `12`

**Solution:** For i = 0 every product is 0. For i = 1 the inner loop adds 1 and 2. For i = 2 it adds 4. The total is 7.

### Question 16 (Block 2)

What is the output of the following code?

```python
n = 1234
c = 0
while n > 0:
    n //= 10
    c += 1
print(c, n)
```

- A. `4 4`
- B. `4 1`
- C. `4 0` **(correct)**
- D. `3 0`

**Solution:** Each pass removes the last digit and counts it. The number has four digits, so c is 4. After the last pass, n is 0.

### Question 17 (Block 3)

What is the output of the following code?

```python
l = [10, 20, 30, 40]
l.pop()
l.pop(0)
l.insert(1, 25)
print(l)
```

- A. `[20, 25, 30]` **(correct)**
- B. `[20, 30, 25]`
- C. `[10, 25, 20, 30]`
- D. `[25, 20, 30]`

**Solution:** `pop()` removes 40, and `pop(0)` removes 10. That leaves [20, 30]. `insert(1, 25)` puts 25 at index 1.

### Question 18 (Block 3)

What is the output of the following code?

```python
a = [1, 2]
b = [a, a]
b[0].append(3)
print(b, len(b[1]))
```

- A. `[[1, 2, 3], [1, 2, 3]] 3` **(correct)**
- B. `[[1, 2, 3], [1, 2]] 3`
- C. `[[1, 2, 3], [1, 2, 3]] 2`
- D. `[[1, 2], [1, 2]] 2`

**Solution:** Both items of `b` are the same list object `a`. Appending through one shows in both.

### Question 19 (Block 3)

What is the output of the following code?

```python
t = (1, 2) + (3,)
print(t, len(t), t[::-1], 2 in t)
```

- A. `(1, 2, 3) 3 (3, 2, 1) False`
- B. `(1, 2, 3) 3 (1, 2, 3) True`
- C. `(1, 2, 3) 3 (3, 2, 1) True` **(correct)**
- D. `[1, 2, 3] 3 [3, 2, 1] True`

**Solution:** Adding two tuples makes a new tuple of three items. A slice with step -1 reverses it. The test `2 in t` is True.

### Question 20 (Block 3)

What is the output of the following code?

```python
d = {}
for w in ["a", "b", "a", "c", "a"]:
    d[w] = d.get(w, 0) + 1
print(d)
```

- A. `{'a': 5}`
- B. `{'a': 1, 'b': 1, 'c': 1}`
- C. `{'a': 3, 'b': 2, 'c': 1}`
- D. `{'a': 3, 'b': 1, 'c': 1}` **(correct)**

**Solution:** `get(w, 0)` gives the current count or 0 for a new word. The word a appears three times, and b and c appear once.

### Question 21 (Block 3)

What is the output of the following code?

```python
s = "level"
print(s == s[::-1], s.upper(), s.replace("e", "3"), s.index("v"))
```

- A. `True LEVEL l3v3l 3`
- B. `True LEVEL l3v3l 2` **(correct)**
- C. `False LEVEL l3v3l 2`
- D. `True level l3v3l 2`

**Solution:** The word reads the same reversed, so the first test is True. `upper()` and `replace` give LEVEL and l3v3l. The first v is at index 2.

### Question 22 (Block 3)

Which of the following lines raise an error? (Select two answers)

```python
d = {'a': 1}
lst = [1, 2]
```

- A. `d['b']` **(correct)**
- B. `d.get('b')`
- C. `lst[2]` **(correct)**
- D. `lst[1]`

**Solution:** A missing key raises KeyError with square brackets. Index 2 is out of range for a list of two items. `get` returns None instead of raising an error.

### Question 23 (Block 3)

What is the output of the following code?

```python
words = ["pear", "fig", "apple"]
words.sort()
print(words, words.index("fig"))
```

- A. `['apple', 'fig', 'pear'] 0`
- B. `['apple', 'pear', 'fig'] 1`
- C. `['apple', 'fig', 'pear'] 1` **(correct)**
- D. `['fig', 'apple', 'pear'] 0`

**Solution:** `sort()` puts the words in alphabetical order. The word fig is then at index 1.

### Question 24 (Block 3)

What is the output of the following code?

```python
d = {"x": 1, "y": 2}
for k, v in d.items():
    d[k] = v * 10
print(d, list(d.values()))
```

- A. `{'x': 10, 'y': 20} [1, 2]`
- B. `{'x': 10, 'y': 20} [10, 20]` **(correct)**
- C. `{'x': 1, 'y': 2} [10, 20]`
- D. `{'x': 1, 'y': 2} [1, 2]`

**Solution:** Changing the value of an existing key during the loop is allowed. Both values are multiplied by 10.

### Question 25 (Block 3)

What is the output of the following code?

```python
s = "a1b2c3"
digits = ""
letters = ""
for ch in s:
    if ch.isdigit():
        digits += ch
    else:
        letters += ch
print(letters, digits, len(s))
```

- A. `abc 123 3`
- B. `123 abc 6`
- C. `abc 321 6`
- D. `abc 123 6` **(correct)**

**Solution:** Digits go to one string and letters go to the other, in order. The original string has six characters.

### Question 26 (Block 4)

What is the output of the following code?

```python
def f(a, b=1, c=2):
    return a * 10 + b * 5 + c

print(f(1), f(1, 2), f(1, c=0))
```

- A. `17 22 15` **(correct)**
- B. `13 22 15`
- C. `17 17 15`
- D. `17 22 12`

**Solution:** `f(1)` uses both defaults: 10 + 5 + 2 is 17. `f(1, 2)` is 10 + 10 + 2, which is 22. `f(1, c=0)` is 10 + 5 + 0, which is 15.

### Question 27 (Block 4)

What is the output of the following code?

```python
def swap(p):
    p[0], p[1] = p[1], p[0]

v = [1, 2]
swap(v)
print(v)
```

- A. `[1, 2]`
- B. `[2, 1]` **(correct)**
- C. `[1, 1]`
- D. `None`

**Solution:** The function changes the list that was passed in. The two items swap places, so the caller sees [2, 1].

### Question 28 (Block 4)

What is the output of the following code?

```python
x = 1

def f():
    global x
    x = x + 1
    return x

print(f() + f(), x)
```

- A. `5 2`
- B. `3 3`
- C. `5 3` **(correct)**
- D. `4 2`

**Solution:** The first call returns 2, and the second returns 3. Their sum is 5. After both calls, the global x is 3.

### Question 29 (Block 4)

What is the output of the following code?

```python
def g(a):
    if a:
        return "yes"

print(g(0), g(5))
```

- A. `None yes` **(correct)**
- B. `None None`
- C. `no yes`
- D. `yes yes`

**Solution:** The number 0 is false, so `g(0)` reaches the end with no `return` and gives None. `g(5)` returns yes.

### Question 30 (Block 4)

What is the output of the following code?

```python
for v in [2, 0]:
    try:
        r = 8 / v
    except ZeroDivisionError:
        print("z", end=" ")
    else:
        print(r, end=" ")
    finally:
        print("f", end=" ")
```

- A. `4 f z f`
- B. `4.0 z f`
- C. `4.0 f z`
- D. `4.0 f z f` **(correct)**

**Solution:** For v = 2, the division works, so the `else` block prints 4.0. For v = 0, the `except` block prints z. The `finally` block prints f both times.

### Question 31 (Block 4)

What is the output of the following code?

```python
try:
    try:
        int("x")
    except TypeError:
        print("T")
except ValueError:
    print("V")
```

- A. `The program crashes`
- B. `V` **(correct)**
- C. `T`
- D. `T V`

**Solution:** The inner `int("x")` raises ValueError. The inner `except TypeError` does not match, so the error moves out. The outer `except ValueError` catches it.

### Question 32 (Block 4)

Which of the following calls are valid? (Select two answers)

```python
def f(a, b=0, c=0):
    return a + b + c
```

- A. `f(1, 2, 3, 4)`
- B. `f()`
- C. `f(c=1, a=2)` **(correct)**
- D. `f(1, 2, 3)` **(correct)**

**Solution:** `a` is required, and b and c are optional. Keyword arguments can come in any order. `f()` is missing a, and `f(1, 2, 3, 4)` has too many arguments.

### Question 33 (Block 4)

What is the output of the following code?

```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(7))
```

- A. `21`
- B. `7`
- C. `8`
- D. `13` **(correct)**

**Solution:** The Fibonacci sequence runs 0, 1, 1, 2, 3, 5, 8, 13. So `fib(7)` is 13.

### Question 34 (Block 4)

What is the output of the following code?

```python
def need(x):
    if x is None:
        raise ValueError("missing")
    return x

try:
    need(None)
except ValueError as e:
    print("E:", e)
print(need(3))
```

- A. `missing 3`
- B. `E: missing`
- C. `E: None 3`
- D. `E: missing 3` **(correct)**

**Solution:** `need(None)` raises ValueError with the message missing. The `except` block prints it with `e`. Then `need(3)` returns 3.

### Question 35 (Block 4)

What is the output of the following code?

```python
def pair(a, b):
    return a + b, a * b

s, p = pair(3, 4)
print(s, p, pair(2, 5)[1])
```

- A. `7 12 (7, 10)`
- B. `7 12 10` **(correct)**
- C. `7 12 7`
- D. `12 7 10`

**Solution:** The function returns the sum and the product as a tuple. `pair(3, 4)` unpacks into 7 and 12. `pair(2, 5)[1]` takes the second item of (7, 10), which is 10.
