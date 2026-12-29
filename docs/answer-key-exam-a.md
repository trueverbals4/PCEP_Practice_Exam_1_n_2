# Exam A - Answer Key and Solutions

Hoodtronics LLC — Indianapolis, IN

Pass mark: 70 percent. Multi-select questions are scored all-or-nothing.

Study more with the Python Institute's courses and practice tests on Edube: https://edube.org/

## Quick key

| Q | Answer |
|---|---|
| 1 | A |
| 2 | A |
| 3 | A, D |
| 4 | D |
| 5 | B |
| 6 | D |
| 7 | C |
| 8 | B |
| 9 | A |
| 10 | D |
| 11 | C |
| 12 | C |
| 13 | A |
| 14 | A |
| 15 | A |
| 16 | D |
| 17 | C |
| 18 | B |
| 19 | D |
| 20 | D |
| 21 | C |
| 22 | B |
| 23 | D |
| 24 | B |
| 25 | D |
| 26 | B |
| 27 | A |
| 28 | D |
| 29 | B |
| 30 | C |
| 31 | A |
| 32 | A |
| 33 | B |
| 34 | C |
| 35 | D |

## Solutions

### Question 1 (Block 1)

What is the output of the following code?

```python
print("x", "y", sep="-", end="!")
print("z")
```

- A. `x-y!z` **(correct)**
- B. `x y z`
- C. `x-y-z`
- D. `x-y! z`

**Solution:** `sep` goes between the items of one print. `end` replaces the newline after the first print. So the second print continues on the same line.

### Question 2 (Block 1)

What is the output if the user enters two lines containing `ab` and `3` respectively?

```python
a = input()
b = int(input())
print(a * b)
```

- A. `ababab` **(correct)**
- B. `3ab`
- C. `TypeError`
- D. `ab3`

**Solution:** `a` holds the string ab. `int(input())` turns the text 3 into the number 3. A string times an integer repeats the string.

### Question 3 (Block 1)

Which of the following variable names are illegal? (Select two answers)

- A. `my-var` **(correct)**
- B. `Score`
- C. `_total`
- D. `2nd_place` **(correct)**

**Solution:** A name cannot contain a hyphen. A name cannot start with a digit. `_total` and `Score` are legal, and names are case-sensitive.

### Question 4 (Block 1)

What is the output of the following code?

```python
print(17 // 5, 17 % 5, 2 ** 3)
```

- A. `3 2 6`
- B. `3 3 8`
- C. `3.4 2 8`
- D. `3 2 8` **(correct)**

**Solution:** `//` gives the whole-number quotient, so 17 // 5 is 3. `%` gives the remainder, 2. `**` raises to a power, so 2 ** 3 is 8.

### Question 5 (Block 1)

What is the output of the following code?

```python
x = 5
y = 8
print(x > 3 and y < 5 or x == 5)
```

- A. `SyntaxError`
- B. `True` **(correct)**
- C. `5`
- D. `False`

**Solution:** `and` binds tighter than `or`. First, `x > 3 and y < 5` is True and False, which is False. Then False or `x == 5` is False or True, which is True.

### Question 6 (Block 1)

What is the output of the following code?

```python
print(12 & 10, 12 | 10, 12 ^ 10)
```

- A. `8 6 14`
- B. `12 10 2`
- C. `14 8 6`
- D. `8 14 6` **(correct)**

**Solution:** 12 is 1100 and 10 is 1010 in binary. AND keeps columns where both bits are 1: 1000, which is 8. OR keeps columns where either bit is 1: 1110, which is 14. XOR keeps columns that differ: 0110, which is 6.

### Question 7 (Block 2)

What is the output of the following code?

```python
n = 3
while n > 0:
    n -= 1
else:
    print("done", n)
```

- A. `Nothing is printed`
- B. `done 1`
- C. `done 0` **(correct)**
- D. `done 3`

**Solution:** The `while` test runs before each pass, so n goes 3, 2, 1, 0. The loop ends without a `break`, so the `else` block runs and prints done 0.

### Question 8 (Block 2)

What is the output of the following code?

```python
for i in range(5):
    if i == 3:
        break
else:
    print("no break")
print(i)
```

- A. `no break 3`
- B. `3` **(correct)**
- C. `no break 4`
- D. `4`

**Solution:** At i = 3 the `break` fires. The `else` of a loop is skipped after a `break`. The variable i keeps its last value, 3.

### Question 9 (Block 2)

What is the output of the following code?

```python
total = 0
for i in range(6):
    if i % 2 == 0:
        continue
    total += i
print(total)
```

- A. `9` **(correct)**
- B. `12`
- C. `6`
- D. `15`

**Solution:** `continue` skips the addition for even values of i. Only 1, 3 and 5 are added. The total is 9.

### Question 10 (Block 2)

What is the output of the following code?

```python
print(list(range(10, 0, -3)))
```

- A. `[7, 4, 1]`
- B. `[10, 7, 4, 1, 0]`
- C. `[10, 7, 4]`
- D. `[10, 7, 4, 1]` **(correct)**

**Solution:** The step is -3, so the values are 10, 7, 4, 1. The next value, -2, is already past the stop value 0. The stop value itself is never included.

### Question 11 (Block 2)

How many stars does the following code send to the console?

```python
for i in range(3):
    for j in range(i):
        print("*", end="")
```

- A. `zero`
- B. `two`
- C. `three` **(correct)**
- D. `six`

**Solution:** For i = 0, `range(0)` is empty. For i = 1 the inner loop runs once, and for i = 2 it runs twice. That is 0 + 1 + 2 = 3 stars.

### Question 12 (Block 2)

What is the output of the following code?

```python
x = 20
if x % 3 == 0 and x % 5 == 0:
    print("both")
elif x % 3 == 0:
    print("three")
elif x % 5 == 0:
    print("five")
else:
    print("none")
```

- A. `both`
- B. `three`
- C. `five` **(correct)**
- D. `none`

**Solution:** 20 is not divisible by 3, so the first two tests fail. `20 % 5 == 0` is true, so five prints. Only the first true branch runs.

### Question 13 (Block 2)

How many stars does the following code send to the console?

```python
for i in range(2, -1):
    print("*", end="")
```

- A. `zero` **(correct)**
- B. `one`
- C. `two`
- D. `three`

**Solution:** The default step is +1. Counting up from 2 can never reach -1. So the range is empty and the loop body never runs.

### Question 14 (Block 2)

What is the output of the following code?

```python
i = 1
while i < 20:
    i *= 2
print(i)
```

- A. `32` **(correct)**
- B. `40`
- C. `16`
- D. `20`

**Solution:** i doubles each pass: 1, 2, 4, 8, 16, 32. At 16 the test 16 < 20 is true, so i becomes 32. At 32 the test fails, and 32 is printed.

### Question 15 (Block 2)

What does the `continue` statement do inside a loop?

- A. `It skips the rest of the current pass and starts the next pass` **(correct)**
- B. `It leaves the loop completely`
- C. `It does nothing and only marks the loop`
- D. `It restarts the whole loop from the first value`

**Solution:** `continue` ends only the current pass. The loop then moves on to the next value. `break` is the statement that leaves the loop.

### Question 16 (Block 2)

What is the output of the following code?

```python
for ch in "abc":
    print(ch.upper(), end="")
```

- A. `A B C`
- B. `abc`
- C. `aBC`
- D. `ABC` **(correct)**

**Solution:** `upper()` turns each letter into a capital. `end=""` stops the newline after each print. The letters join as ABC.

### Question 17 (Block 3)

What is the output of the following code?

```python
nums = [10, 20, 30, 40, 50]
print(nums[1:-1])
```

- A. `[20, 30, 40, 50]`
- B. `[10, 20, 30, 40]`
- C. `[20, 30, 40]` **(correct)**
- D. `[20, 30]`

**Solution:** Index 1 holds 20, so the slice starts there. The stop -1 means up to, but not including, the last item. That leaves 20, 30 and 40.

### Question 18 (Block 3)

What is the output of the following code?

```python
lst = [3, 1, 2]
lst.append(4)
lst.sort()
lst.reverse()
print(lst)
```

- A. `[1, 2, 3, 4]`
- B. `[4, 3, 2, 1]` **(correct)**
- C. `[3, 1, 2, 4]`
- D. `[4, 2, 1, 3]`

**Solution:** Append gives [3, 1, 2, 4]. Sort gives [1, 2, 3, 4]. Reverse gives [4, 3, 2, 1].

### Question 19 (Block 3)

What is the output of the following code?

```python
a = [1, 2]
b = a
b.append(3)
c = a[:]
c.append(4)
print(a, c)
```

- A. `[1, 2] [1, 2, 3, 4]`
- B. `[1, 2, 3, 4] [1, 2, 3, 4]`
- C. `[1, 2, 3] [1, 2, 4]`
- D. `[1, 2, 3] [1, 2, 3, 4]` **(correct)**

**Solution:** `b = a` gives the same list a second name, so `b.append(3)` changes a. The slice `a[:]` makes a copy. The 4 goes only into c.

### Question 20 (Block 3)

Which snippet raises a TypeError because tuples are immutable?

- A.

  ```python
  t = (1, 2)
  print(t + (3,))
  ```
- B.

  ```python
  t = (1, 2)
  print(len(t))
  ```
- C.

  ```python
  t = (1, 2)
  print(t[0])
  ```
- D. **(correct)**

  ```python
  t = (1, 2)
  t[0] = 5
  ```

**Solution:** Tuples cannot change after they are created. Assigning to `t[0]` raises TypeError. The other snippets only read the tuple or build a new one.

### Question 21 (Block 3)

What is the output of the following code?

```python
d = {"a": 1, "b": 2}
d["c"] = 3
print(len(d), "b" in d)
```

- A. `3 False`
- B. `2 True`
- C. `3 True` **(correct)**
- D. `3 b`

**Solution:** Adding the key c gives 3 entries. The `in` operator checks keys, and b is a key. So the output is 3 True.

### Question 22 (Block 3)

What is the output of the following code?

```python
d = {"x": 2, "y": 5}
total = 0
for v in d.values():
    total += v
print(total)
```

- A. `2`
- B. `7` **(correct)**
- C. `25`
- D. `xy`

**Solution:** `values()` gives 2 and then 5. The loop adds them to the total, which is 7.

### Question 23 (Block 3)

What happens when the following code runs?

```python
d = {"k": 1}
print(d["z"])
```

- A. `ValueError`
- B. `None is printed`
- C. `IndexError`
- D. `KeyError` **(correct)**

**Solution:** Square brackets on a dictionary with a missing key raise KeyError. IndexError is for missing positions in lists and tuples.

### Question 24 (Block 3)

What is the output of the following code?

```python
print([n * 2 for n in range(4) if n % 2 == 1])
```

- A. `[0, 4]`
- B. `[2, 6]` **(correct)**
- C. `[2, 4, 6]`
- D. `[1, 3]`

**Solution:** Only n = 1 and n = 3 pass the `if` test. Each is doubled. The result is [2, 6].

### Question 25 (Block 3)

What is the output of the following code?

```python
lst = [1, 2, 3]
lst.insert(1, 9)
del lst[0]
print(lst)
```

- A. `[9, 1, 2, 3]`
- B. `[1, 9, 2, 3]`
- C. `[2, 9, 3]`
- D. `[9, 2, 3]` **(correct)**

**Solution:** Inserting 9 at position 1 gives [1, 9, 2, 3]. Then `del lst[0]` removes the 1. The result is [9, 2, 3].

### Question 26 (Block 4)

What is the output of the following code?

```python
def power(base, exp=2):
    return base ** exp

print(power(3), power(2, 5))
```

- A. `TypeError`
- B. `9 32` **(correct)**
- C. `9 25`
- D. `6 10`

**Solution:** The first call uses the default exp = 2, so 3 ** 2 is 9. The second call passes 5, so 2 ** 5 is 32.

### Question 27 (Block 4)

What is the output of the following code?

```python
def f(a, b=1, c=2):
    return a + b * c

print(f(1, c=5))
```

- A. `6` **(correct)**
- B. `TypeError`
- C. `10`
- D. `11`

**Solution:** `a` is 1, `b` keeps its default 1, and `c` is 5. Multiplication goes first: 1 * 5 is 5. Then 1 + 5 is 6.

### Question 28 (Block 4)

What is the output of the following code?

```python
def calc():
    x = 4

print(calc())
```

- A. `NameError`
- B. `4`
- C. `0`
- D. `None` **(correct)**

**Solution:** The function has no `return` statement, so it gives back None. The variable x lives only inside the function.

### Question 29 (Block 4)

What is the output of the following code?

```python
x = 10

def change():
    x = 5

change()
print(x)
```

- A. `15`
- B. `10` **(correct)**
- C. `NameError`
- D. `5`

**Solution:** The line `x = 5` inside the function creates a new local variable. The global x is never touched, so it stays 10.

### Question 30 (Block 4)

What is the output of the following code?

```python
def f(n):
    if n <= 1:
        return 1
    return n * f(n - 1)

print(f(4))
```

- A. `10`
- B. `4`
- C. `24` **(correct)**
- D. `16`

**Solution:** f(4) = 4 * f(3), f(3) = 3 * f(2), f(2) = 2 * f(1), and f(1) returns 1. Going back up the values are 1, 2, 6 and 24.

### Question 31 (Block 4)

What happens when the following code runs?

```python
def f(a, b):
    return a - b

print(f(b=1, 5))
```

- A. `SyntaxError` **(correct)**
- B. `TypeError`
- C. `-4`
- D. `4`

**Solution:** A positional argument cannot follow a keyword argument. Python rejects the line before running anything. That makes it a SyntaxError.

### Question 32 (Block 4)

What is the output of the following code?

```python
try:
    print(int("x"))
except ValueError:
    print("V")
except Exception:
    print("E")
```

- A. `V` **(correct)**
- B. `V E`
- C. `E`
- D. `ValueError`

**Solution:** `int("x")` raises ValueError. The first matching `except` block runs and prints V. Python skips the remaining blocks.

### Question 33 (Block 4)

What is the output of the following code?

```python
def a():
    return b()

def b():
    return 1 / 0

try:
    a()
except ZeroDivisionError:
    print("caught")
```

- A. `ZeroDivisionError`
- B. `caught` **(correct)**
- C. `Nothing is printed`
- D. `None`

**Solution:** The error starts inside `b` and travels back to the caller. The `try` block around `a()` catches it, so caught is printed.

### Question 34 (Block 4)

Which expression raises a ValueError?

- A. `str(4.5)`
- B. `int(4.5)`
- C. `int("4.5")` **(correct)**
- D. `float("4.5")`

**Solution:** `int("4.5")` fails because the text is not a whole-number string. The other three are valid conversions.

### Question 35 (Block 4)

What is the output of the following code?

```python
def mm(a, b):
    return a + b, a * b

s, p = mm(3, 4)
print(s, p)
```

- A. `TypeError`
- B. `(7, 12)`
- C. `12 7`
- D. `7 12` **(correct)**

**Solution:** The function returns the tuple (7, 12). Tuple unpacking puts 7 into `s` and 12 into `p`.
