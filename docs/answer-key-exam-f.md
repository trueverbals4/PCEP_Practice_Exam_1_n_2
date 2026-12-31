# Exam F - Answer Key and Solutions

Hoodtronics LLC — Indianapolis, IN

Pass mark: 70 percent. Multi-select questions are scored all-or-nothing.

Study more with the Python Institute's courses and practice tests on Edube: https://edube.org/

## Quick key

| Q | Answer |
|---|---|
| 1 | D |
| 2 | A |
| 3 | C, D |
| 4 | B |
| 5 | D |
| 6 | B |
| 7 | A |
| 8 | D |
| 9 | D |
| 10 | C |
| 11 | D |
| 12 | C, D |
| 13 | B |
| 14 | C |
| 15 | D |
| 16 | D |
| 17 | A |
| 18 | B |
| 19 | A |
| 20 | A |
| 21 | C |
| 22 | A, D |
| 23 | C |
| 24 | A |
| 25 | A |
| 26 | B |
| 27 | A |
| 28 | D |
| 29 | B |
| 30 | D |
| 31 | B |
| 32 | B, C |
| 33 | B |
| 34 | C |
| 35 | D |

## Solutions

### Question 1 (Block 1)

What is the output of the following code?

```python
print("a" + "b" * 2, "-" * 3, sep="|")
```

- A. `abab|---`
- B. `abb|-3`
- C. `ab2|---`
- D. `abb|---` **(correct)**

**Solution:** Repetition comes before joining, so "b" * 2 is bb and the first item is abb. The second item is three hyphens. The separator is a vertical bar.

### Question 2 (Block 1)

What is the output if the user enters `12`?

```python
n = input()
print(n + "!", int(n) / 4)
```

- A. `12! 3.0` **(correct)**
- B. `3.0 12!`
- C. `12! 3.00`
- D. `12! 3`

**Solution:** `input()` gives the text 12, and adding "!" joins them. `int(n) / 4` is true division, so it gives the float 3.0.

### Question 3 (Block 1)

Which of the following variable names are illegal? (Select two answers)

- A. `_x1`
- B. `Total`
- C. `for` **(correct)**
- D. `my-name` **(correct)**

**Solution:** A hyphen is not allowed in a name, and `for` is a reserved word. `_x1` and `Total` are legal.

### Question 4 (Block 1)

What is the output of the following code?

```python
print(17 // 5, 17 % 5, -17 // 5, 17 / 5)
```

- A. `3 3 -4 3.4`
- B. `3 2 -4 3.4` **(correct)**
- C. `3 2 -3 3.4`
- D. `3 2 -4 3`

**Solution:** `//` rounds down, so 17 // 5 is 3 and -17 // 5 is -4. The remainder is 2. `/` keeps the fraction, giving 3.4.

### Question 5 (Block 1)

What is the output of the following code?

```python
print(not (3 > 2 and 1 > 2), 3 > 2 or 1 / 0 > 0, 2 == 2.0)
```

- A. `True ZeroDivisionError True`
- B. `True True False`
- C. `False True True`
- D. `True True True` **(correct)**

**Solution:** `1 > 2` is false, so the `and` is false and `not` makes it True. The `or` stops at the true left side, so the division never runs. Also 2 == 2.0 is True.

### Question 6 (Block 1)

What is the output of the following code?

```python
x = "5"
y = int(x) * 2
z = x * 2
print(y, z, type(y) == type(z))
```

- A. `10 55 True`
- B. `10 55 False` **(correct)**
- C. `10 10 True`
- D. `55 55 False`

**Solution:** `int(x) * 2` is the number 10. `x * 2` repeats the text, giving 55. An integer and a string have different types, so the comparison is False.

### Question 7 (Block 2)

What is the output of the following code?

```python
for i in range(1, 10, 4):
    print(i, end=" ")
```

- A. `1 5 9` **(correct)**
- B. `1 4 7`
- C. `1 5`
- D. `1 5 9 13`

**Solution:** range(1, 10, 4) gives 1, 5 and 9. The next value, 13, is past the stop of 10.

### Question 8 (Block 2)

What is the output of the following code?

```python
n = 3
while n:
    print(n, end=" ")
    n -= 1
```

- A. `2 1 0`
- B. `3 2 1 0`
- C. `3 2`
- D. `3 2 1` **(correct)**

**Solution:** The value 0 is false, so the loop stops before printing it. n prints as 3, 2 and 1.

### Question 9 (Block 2)

What is the output of the following code?

```python
for i in range(3):
    print(i, end=" ")
else:
    print("end")
```

- A. `0 1 end`
- B. `end`
- C. `0 1 2`
- D. `0 1 2 end` **(correct)**

**Solution:** There is no `break`, so the loop ends normally. Then the `else` block runs and prints end.

### Question 10 (Block 2)

What is the output of the following code?

```python
c = 0
for i in range(4):
    for j in range(4):
        if i < j:
            c += 1
print(c)
```

- A. `4`
- B. `16`
- C. `6` **(correct)**
- D. `10`

**Solution:** The count rises only when i is less than j. The pairs are (0,1), (0,2), (0,3), (1,2), (1,3) and (2,3). That is 6.

### Question 11 (Block 2)

What is the output of the following code?

```python
x = 0
if x:
    print("T")
if not x:
    print("N")
else:
    print("Y")
```

- A. `Y`
- B. `T N`
- C. `T Y`
- D. `N` **(correct)**

**Solution:** The first `if` is false because 0 is false. The second `if not x` is true, so N prints. Its `else` branch is skipped.

### Question 12 (Block 2)

Which of the following statements are true? (Select two answers)

- A. `A loop `else` runs after a `break`.`
- B. ``pass` ends the loop.`
- C. ``continue` skips the rest of the current pass.` **(correct)**
- D. ``break` ends the innermost loop at once.` **(correct)**

**Solution:** `pass` does nothing at all. A loop `else` is skipped when a `break` runs.

### Question 13 (Block 2)

What is the output of the following code?

```python
total = 0
for i in range(1, 8):
    if i % 3 == 0:
        continue
    total += i
print(total)
```

- A. `16`
- B. `19` **(correct)**
- C. `28`
- D. `9`

**Solution:** `continue` skips 3 and 6. The loop adds 1, 2, 4, 5 and 7, which makes 19.

### Question 14 (Block 2)

What is the output of the following code?

```python
i = 0
while True:
    i += 1
    if i % 4 == 0:
        break
print(i)
```

- A. `5`
- B. `0`
- C. `4` **(correct)**
- D. `3`

**Solution:** i goes 1, 2, 3 and then 4. At 4, the test `i % 4 == 0` is true, so the loop breaks. Then 4 prints.

### Question 15 (Block 2)

What is the output of the following code?

```python
for i in range(3):
    for j in range(3):
        if j > i:
            continue
        print(j, end="")
```

- A. `000111222`
- B. `0 1 2`
- C. `012012012`
- D. `001012` **(correct)**

**Solution:** `continue` skips any j that is larger than i. i = 0 prints 0. i = 1 prints 01. i = 2 prints 012. Joined together, that is 001012.

### Question 16 (Block 2)

What is the output of the following code?

```python
n = 5
r = 1
while n > 1:
    r *= n
    n -= 1
print(r, n)
```

- A. `24 1`
- B. `120 0`
- C. `120 5`
- D. `120 1` **(correct)**

**Solution:** The loop multiplies r by 5, 4, 3 and 2. That gives 120. The loop stops when n is 1.

### Question 17 (Block 3)

What is the output of the following code?

```python
a = [3, 1, 2]
b = sorted(a)
print(a, b)
```

- A. `[3, 1, 2] [1, 2, 3]` **(correct)**
- B. `[1, 2, 3] [1, 2, 3]`
- C. `[1, 2, 3] [3, 1, 2]`
- D. `[3, 1, 2] [3, 1, 2]`

**Solution:** `sorted()` returns a new sorted list and leaves the original alone.

### Question 18 (Block 3)

What is the output of the following code?

```python
lst = [1, 2, 3, 4, 5]
print(lst[1:4], lst[::2], lst[-2:])
```

- A. `[2, 3, 4] [1, 3, 5] [5]`
- B. `[2, 3, 4] [1, 3, 5] [4, 5]` **(correct)**
- C. `[2, 3, 4, 5] [1, 3, 5] [4, 5]`
- D. `[1, 2, 3] [1, 3, 5] [4, 5]`

**Solution:** `lst[1:4]` takes indexes 1 to 3. `lst[::2]` takes every second item. `lst[-2:]` takes the last two.

### Question 19 (Block 3)

What is the output of the following code?

```python
d = {"a": 1}
d.update({"b": 2, "a": 5})
print(d)
```

- A. `{'a': 5, 'b': 2}` **(correct)**
- B. `{'b': 2, 'a': 5}`
- C. `{'a': 1, 'b': 2}`
- D. `{'a': 5}`

**Solution:** `update` adds new keys and replaces the value of existing keys. Key a becomes 5, and key b is added at the end.

### Question 20 (Block 3)

What is the output of the following code?

```python
t = (5,)
u = (5)
print(type(t), type(u))
```

- A. `<class 'tuple'> <class 'int'>` **(correct)**
- B. `<class 'int'> <class 'tuple'>`
- C. `<class 'tuple'> <class 'tuple'>`
- D. `<class 'int'> <class 'int'>`

**Solution:** A one-item tuple needs a trailing comma, as in `(5,)`. Without the comma, `(5)` is just the number 5 in brackets.

### Question 21 (Block 3)

What is the output of the following code?

```python
s = "  Hello, World  "
print(s.strip().lower().replace("l", "L"))
```

- A. `hello, world`
- B. `HeLLo, WorLd`
- C. `heLLo, worLd` **(correct)**
- D. `heLLo,worLd`

**Solution:** `strip()` removes the outer spaces. `lower()` makes every letter small. Then `replace` turns each l into L.

### Question 22 (Block 3)

Which of the following expressions are True? (Select two answers)

```python
x = [1, 2, 3]
y = x
z = x[:]
```

- A. `z == x` **(correct)**
- B. `z is x`
- C. `y is z`
- D. `y is x` **(correct)**

**Solution:** `y = x` gives a second name for the same list, so `y is x` is True. `x[:]` is a separate list with equal contents, so `z == x` is True but `z is x` is False.

### Question 23 (Block 3)

What is the output of the following code?

```python
d = {"a": 1, "b": 2, "c": 3}
total = 0
for k in d:
    total += d[k]
print(total, "b" in d, 2 in d)
```

- A. `6 True True`
- B. `6 False False`
- C. `6 True False` **(correct)**
- D. `3 True False`

**Solution:** Looping over a dictionary gives its keys, so the loop adds the values 1, 2 and 3. The `in` test checks keys only. "b" is a key, but 2 is a value.

### Question 24 (Block 3)

What is the output of the following code?

```python
words = ["b", "a", "c"]
words.append("d")
words.reverse()
r = words.pop(0)
print(words, r)
```

- A. `['c', 'a', 'b'] d` **(correct)**
- B. `['a', 'b', 'd'] d`
- C. `['d', 'c', 'a', 'b'] d`
- D. `['c', 'a', 'b'] c`

**Solution:** After the append and reverse, the list is ['d', 'c', 'a', 'b']. `pop(0)` removes and returns the first item, d.

### Question 25 (Block 3)

What is the output of the following code?

```python
s = "banana"
print(s.count("an"), s.find("n"), s.index("a"))
```

- A. `2 2 1` **(correct)**
- B. `3 2 1`
- C. `2 3 1`
- D. `2 2 0`

**Solution:** The text "an" appears twice in banana. `find("n")` gives the first n at index 2. The first a is at index 1.

### Question 26 (Block 4)

What is the output of the following code?

```python
def area(w, h=2):
    return w * h

print(area(3), area(h=5, w=2), area(4, 4))
```

- A. `6 10 8`
- B. `6 10 16` **(correct)**
- C. `12 10 16`
- D. `6 7 16`

**Solution:** The default h is 2, so `area(3)` is 6. Keyword arguments can come in any order, so `area(h=5, w=2)` is 10. `area(4, 4)` is 16.

### Question 27 (Block 4)

What is the output of the following code?

```python
def f(n):
    n += 1
    return n

a = 1
a = f(a)
a = f(a)
print(a)
```

- A. `3` **(correct)**
- B. `4`
- C. `2`
- D. `1`

**Solution:** Each call returns the number plus 1, and the result is stored back in a. So a goes from 1 to 2 and then 3.

### Question 28 (Block 4)

What is the output of the following code?

```python
def show(x):
    if x > 0:
        return "pos"

print(show(-1))
```

- A. `0`
- B. `pos`
- C. `False`
- D. `None` **(correct)**

**Solution:** The `if` test is false for -1, so the function reaches its end with no `return`. Such a function returns None.

### Question 29 (Block 4)

What is the output of the following code?

```python
total = 0

def add(n):
    global total
    total += n

add(2)
add(5)
print(total)
```

- A. `UnboundLocalError`
- B. `7` **(correct)**
- C. `5`
- D. `0`

**Solution:** `global total` lets the function change the outer variable. The two calls add 2 and 5.

### Question 30 (Block 4)

What is the output of the following code?

```python
def f():
    try:
        return "try"
    finally:
        print("fin")

print(f())
```

- A. `fin`
- B. `try fin`
- C. `try`
- D. `fin try` **(correct)**

**Solution:** The `finally` block runs before the function hands back its value. So fin prints first, and then the print shows try.

### Question 31 (Block 4)

What is the output of the following code?

```python
for v in ["4", "x", ""]:
    try:
        print(int(v), end=" ")
    except ValueError:
        print("V", end=" ")
```

- A. `4 V`
- B. `4 V V` **(correct)**
- C. `V V V`
- D. `4 x V`

**Solution:** `int("4")` works. `int("x")` and `int("")` both raise ValueError, so each prints V.

### Question 32 (Block 4)

Which of the following lines raise ZeroDivisionError? (Select two answers)

- A. `print(7 % 3)`
- B. `print(1 / 0)` **(correct)**
- C. `print(7 % 0)` **(correct)**
- D. `print(0 / 7)`

**Solution:** Dividing by zero raises the error, and so does taking a remainder with zero. Dividing zero by 7 is fine.

### Question 33 (Block 4)

What is the output of the following code?

```python
def pw(b, e):
    if e == 0:
        return 1
    return b * pw(b, e - 1)

print(pw(2, 5))
```

- A. `10`
- B. `32` **(correct)**
- C. `25`
- D. `64`

**Solution:** The function multiplies b by itself e times. So `pw(2, 5)` is 2 * 2 * 2 * 2 * 2, which is 32.

### Question 34 (Block 4)

What is the output of the following code?

```python
def div(a, b):
    try:
        r = a // b
    except ZeroDivisionError:
        return "zero"
    else:
        return r

print(div(7, 2), div(1, 0))
```

- A. `3 ZeroDivisionError`
- B. `zero zero`
- C. `3 zero` **(correct)**
- D. `3.5 zero`

**Solution:** `7 // 2` is 3, so the `else` block returns it. `1 // 0` raises ZeroDivisionError, and the `except` block returns zero.

### Question 35 (Block 4)

What is the output of the following code?

```python
def sw(a, b):
    return b, a

x, y = sw(1, 2)
print(x, y, sw(3, 4))
```

- A. `1 2 (3, 4)`
- B. `2 1 4 3`
- C. `2 1 [4, 3]`
- D. `2 1 (4, 3)` **(correct)**

**Solution:** A function can return several values as a tuple. `x, y = sw(1, 2)` unpacks it, so x is 2 and y is 1. Printing `sw(3, 4)` shows the tuple.
