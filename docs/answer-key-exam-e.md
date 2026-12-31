# Exam E - Answer Key and Solutions

Hoodtronics LLC — Indianapolis, IN

Pass mark: 70 percent. Multi-select questions are scored all-or-nothing.

Study more with the Python Institute's courses and practice tests on Edube: https://edube.org/

## Quick key

| Q | Answer |
|---|---|
| 1 | B |
| 2 | C |
| 3 | B, D |
| 4 | A |
| 5 | D |
| 6 | A |
| 7 | A |
| 8 | A |
| 9 | C |
| 10 | D |
| 11 | B |
| 12 | B, C |
| 13 | A |
| 14 | C |
| 15 | D |
| 16 | D |
| 17 | D |
| 18 | C |
| 19 | B |
| 20 | A |
| 21 | B, D |
| 22 | C |
| 23 | C |
| 24 | A |
| 25 | D |
| 26 | C |
| 27 | A |
| 28 | B |
| 29 | B |
| 30 | C |
| 31 | D |
| 32 | B, D |
| 33 | C |
| 34 | A |
| 35 | A |

## Solutions

### Question 1 (Block 1)

What is the output of the following code?

```python
print("1", "2", sep="+", end="=")
print(1 + 2)
```

- A. `12=3`
- B. `1+2=3` **(correct)**
- C. `1+2 3`
- D. `1 + 2 = 3`

**Solution:** The first print joins 1 and 2 with a plus sign. Its `end` adds an equals sign, so no newline follows. The second print adds 3 on the same line.

### Question 2 (Block 1)

What is the output if the user enters two lines containing `6` and `2` respectively?

```python
a = input()
b = input()
print(int(a) // int(b), a * 2)
```

- A. `3 62`
- B. `3.0 66`
- C. `3 66` **(correct)**
- D. `3 12`

**Solution:** `int()` turns the text into numbers, so 6 // 2 is 3. Repeating the text "6" twice gives 66.

### Question 3 (Block 1)

Which of the following variable names are legal? (Select two answers)

- A. `class`
- B. `_total` **(correct)**
- C. `2price`
- D. `price2` **(correct)**

**Solution:** `class` is a reserved word. A name cannot start with a digit. `_total` and `price2` follow the naming rules.

### Question 4 (Block 1)

What is the output of the following code?

```python
print(2 + 3 * 4, (2 + 3) * 4, 2 ** 2 ** 3)
```

- A. `14 20 256` **(correct)**
- B. `14 25 256`
- C. `20 20 64`
- D. `14 20 64`

**Solution:** Multiplication comes before addition, so 2 + 3 * 4 is 14. Brackets make (2 + 3) * 4 equal to 20. The `**` operator groups from the right, so 2 ** 2 ** 3 is 2 ** 8, which is 256.

### Question 5 (Block 1)

What is the output of the following code?

```python
x = 7
x -= 2
x *= 3
x //= 4
print(x)
```

- A. `5`
- B. `4`
- C. `3.75`
- D. `3` **(correct)**

**Solution:** x goes 7, then 5, then 15. The last step, `//=`, gives 15 // 4, which is 3. Floor division of integers stays an integer.

### Question 6 (Block 1)

What is the output of the following code?

```python
print(bool(0), bool(""), bool("False"), bool(-1))
```

- A. `False False True True` **(correct)**
- B. `True False True True`
- C. `False True True True`
- D. `False False False True`

**Solution:** The number 0 and the empty string are false. Any non-empty string is true, including "False". Any non-zero number is true.

### Question 7 (Block 2)

What is the output of the following code?

```python
for i in range(5, 0, -2):
    print(i, end=" ")
```

- A. `5 3 1` **(correct)**
- B. `5 3 1 -1`
- C. `4 2 0`
- D. `5 4 3 2 1`

**Solution:** The step of -2 counts down from 5. The values are 5, 3 and 1. The stop value 0 is never included.

### Question 8 (Block 2)

What is the output of the following code?

```python
i = 0
while i < 5:
    i += 2
else:
    print("end", i)
```

- A. `end 6` **(correct)**
- B. `end 5`
- C. `6`
- D. `end 4`

**Solution:** i goes 2, 4, then 6. The loop ends without a `break`, so the `else` block runs. It shows the final i, 6.

### Question 9 (Block 2)

What is the output of the following code?

```python
for n in [2, 4, 6]:
    if n % 3 == 0:
        break
else:
    print("none")
print(n)
```

- A. `none 2`
- B. `none`
- C. `6` **(correct)**
- D. `none 6`

**Solution:** When n reaches 6, `6 % 3` is 0, so the `break` runs. The `else` of a loop is skipped after a `break`. The variable n keeps the value 6.

### Question 10 (Block 2)

What is the output of the following code?

```python
c = 0
for i in range(1, 4):
    for j in range(i):
        c += j
print(c)
```

- A. `3`
- B. `6`
- C. `9`
- D. `4` **(correct)**

**Solution:** The inner loop adds 0 for i = 1. It adds 0 and 1 for i = 2. It adds 0, 1 and 2 for i = 3. The total is 0 + 1 + 3, which is 4.

### Question 11 (Block 2)

What is the output of the following code?

```python
v = 12
if v > 10 and v % 2:
    print("A")
elif v > 10:
    print("B")
else:
    print("C")
```

- A. `A`
- B. `B` **(correct)**
- C. `C`
- D. `A B`

**Solution:** 12 is greater than 10, but `12 % 2` is 0, so the first test is false. The `elif` test, `v > 10`, is true, so B prints.

### Question 12 (Block 2)

Which of the following code snippets run forever? (Select two answers)

- A.

  ```python
  n = 0
  while n < 3:
      n += 1
  ```
- B. **(correct)**

  ```python
  n = 5
  while n > 0:
      n += 1
  ```
- C. **(correct)**

  ```python
  while True:
      pass
  ```
- D.

  ```python
  while True:
      break
  ```

**Solution:** `while True` with no `break` never ends. The second loop makes n larger, so `n > 0` stays true. The other two loops end.

### Question 13 (Block 2)

What is the output of the following code?

```python
for i in range(6):
    if i % 2 == 0:
        continue
    if i > 4:
        break
    print(i, end=" ")
```

- A. `1 3` **(correct)**
- B. `2 4`
- C. `1 3 5`
- D. `1 3 4`

**Solution:** `continue` skips the even values. When i reaches 5, the test `i > 4` is true, so `break` ends the loop. Only 1 and 3 print.

### Question 14 (Block 2)

What is the output of the following code?

```python
for i in range(2, 9, 3):
    pass
print(i)
```

- A. `9`
- B. `5`
- C. `8` **(correct)**
- D. `11`

**Solution:** range(2, 9, 3) gives 2, 5 and 8. The loop variable keeps its last value after the loop, which is 8.

### Question 15 (Block 2)

What is the output of the following code?

```python
n = 10
steps = 0
while n != 1:
    if n % 2 == 0:
        n //= 2
    else:
        n = 3 * n + 1
    steps += 1
print(steps)
```

- A. `5`
- B. `7`
- C. `4`
- D. `6` **(correct)**

**Solution:** n goes 10, 5, 16, 8, 4, 2, 1. That takes six steps, so steps ends at 6.

### Question 16 (Block 2)

What is the output of the following code?

```python
for i in range(3):
    for j in range(3):
        if i + j == 2:
            break
        print(i, j, end=" ")
```

- A. `0 0 0 1`
- B. `0 0 1 0 2 0`
- C. `0 0 0 1 1 0 2 0`
- D. `0 0 0 1 1 0` **(correct)**

**Solution:** `break` stops only the inner loop. It runs as soon as i + j equals 2. So the pairs 0 0, 0 1 and 1 0 print.

### Question 17 (Block 3)

What is the output of the following code?

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a, len(b))
```

- A. `[1, 2, 3] 3`
- B. `[1, 2, 3] 4`
- C. `[1, 2, 3, 4] 3`
- D. `[1, 2, 3, 4] 4` **(correct)**

**Solution:** `b = a` does not copy the list. Both names point to the same list. So the append shows up in `a`, and `b` has four items.

### Question 18 (Block 3)

What is the output of the following code?

```python
t = (1, 2, 3)
print(t[1:], t[-1], len(t))
```

- A. `(2, 3) 2 3`
- B. `(1, 2) 3 3`
- C. `(2, 3) 3 3` **(correct)**
- D. `[2, 3] 3 3`

**Solution:** A slice of a tuple is a tuple. `t[1:]` is (2, 3). Index -1 is the last item, 3. The tuple has three items.

### Question 19 (Block 3)

What is the output of the following code?

```python
d = {"a": 1, "b": 2}
d["c"] = 3
d["a"] = 10
print(len(d), d["a"], list(d))
```

- A. `3 10 [1, 2, 3]`
- B. `3 10 ['a', 'b', 'c']` **(correct)**
- C. `3 1 ['a', 'b', 'c']`
- D. `2 10 ['a', 'b']`

**Solution:** Assigning to a new key adds it, so d has three keys. Assigning to an existing key replaces the value. `list(d)` gives the keys in insertion order.

### Question 20 (Block 3)

What is the output of the following code?

```python
s = "Python"
print(s[1:4], s[::-1][0], s.upper()[:2])
```

- A. `yth n PY` **(correct)**
- B. `yt n PY`
- C. `yth n py`
- D. `yth P PY`

**Solution:** `s[1:4]` takes the characters at index 1, 2 and 3, which are yth. `s[::-1]` reverses the string, and its first character is n. `s.upper()[:2]` is PY.

### Question 21 (Block 3)

Which of the following lines raise an error? (Select two answers)

```python
t = (1, 2)
```

- A. `t + (3,)`
- B. `t.append(3)` **(correct)**
- C. `t * 2`
- D. `t[0] = 5` **(correct)**

**Solution:** A tuple cannot be changed after it is created. Item assignment raises TypeError, and `append` does not exist for tuples. Joining or repeating a tuple makes a new one.

### Question 22 (Block 3)

What is the output of the following code?

```python
lst = [5, 3, 8, 1]
lst.sort()
lst.insert(1, 9)
print(lst)
```

- A. `[1, 3, 9, 5, 8]`
- B. `[1, 9, 3, 5]`
- C. `[1, 9, 3, 5, 8]` **(correct)**
- D. `[9, 1, 3, 5, 8]`

**Solution:** `sort()` orders the list as [1, 3, 5, 8]. Then `insert(1, 9)` puts 9 at index 1 and moves the rest along.

### Question 23 (Block 3)

What is the output of the following code?

```python
d = {"x": 1}
print(d.get("y"), d.get("y", 0), "x" in d)
```

- A. `KeyError`
- B. `None 0 False`
- C. `None 0 True` **(correct)**
- D. `0 0 True`

**Solution:** `get` returns None for a missing key unless you give a default. It never raises KeyError. The test `"x" in d` checks the keys, so it is True.

### Question 24 (Block 3)

What is the output of the following code?

```python
words = "a-b-c".split("-")
print(len(words), "+".join(words))
```

- A. `3 a+b+c` **(correct)**
- B. `3 a-b-c`
- C. `5 a+b+c`
- D. `3 abc`

**Solution:** `split("-")` gives three pieces. `"+".join(words)` joins them with plus signs.

### Question 25 (Block 3)

What is the output of the following code?

```python
x = [1, 2, 3]
y = x[:]
y[0] = 9
print(x, y)
```

- A. `[1, 2, 3] [1, 2, 3]`
- B. `[9, 2, 3] [9, 2, 3]`
- C. `[9, 2, 3] [1, 2, 3]`
- D. `[1, 2, 3] [9, 2, 3]` **(correct)**

**Solution:** The slice `x[:]` makes a real copy. Changing the copy does not change the original.

### Question 26 (Block 4)

What is the output of the following code?

```python
def f(a, b=2, c=3):
    return a + b + c

print(f(1), f(1, c=10))
```

- A. `6 6`
- B. `12 13`
- C. `6 13` **(correct)**
- D. `6 14`

**Solution:** `f(1)` uses both defaults, so the sum is 1 + 2 + 3, which is 6. `f(1, c=10)` keeps b as 2, so the sum is 1 + 2 + 10, which is 13.

### Question 27 (Block 4)

What is the output of the following code?

```python
def g(x):
    x = x + 1
    return x * 2

n = 4
print(g(n), n)
```

- A. `10 4` **(correct)**
- B. `8 4`
- C. `10 5`
- D. `8 5`

**Solution:** The function changes its own copy of x, not the variable n. It returns (4 + 1) * 2, which is 10. The outer n stays 4.

### Question 28 (Block 4)

What is the output of the following code?

```python
def h():
    print("h")

v = h()
print(v)
```

- A. `None`
- B. `h None` **(correct)**
- C. `h h`
- D. `h`

**Solution:** Calling `h()` prints h. The function has no `return`, so `v` is None. The second print shows None.

### Question 29 (Block 4)

What is the output of the following code?

```python
x = 5

def f():
    x = 10
    return x

print(f(), x)
```

- A. `5 10`
- B. `10 5` **(correct)**
- C. `10 10`
- D. `5 5`

**Solution:** The `x` inside the function is a new local variable. It does not change the outer x, which stays 5.

### Question 30 (Block 4)

What is the output of the following code?

```python
try:
    n = int("7")
except ValueError:
    print("E", end=" ")
else:
    print("O", end=" ")
finally:
    print("F")
```

- A. `O`
- B. `E O F`
- C. `O F` **(correct)**
- D. `E F`

**Solution:** `int("7")` works, so there is no exception. The `else` block runs and prints O. The `finally` block always runs and prints F.

### Question 31 (Block 4)

What is the output of the following code?

```python
d = {}
try:
    print(d["k"])
except IndexError:
    print("I")
except KeyError:
    print("K")
```

- A. `I K`
- B. `The program crashes`
- C. `I`
- D. `K` **(correct)**

**Solution:** A missing dictionary key raises KeyError. The `IndexError` branch does not match, so the `KeyError` branch runs.

### Question 32 (Block 4)

Which of the following calls are valid? (Select two answers)

```python
def f(x, y, z=0):
    return x + y + z
```

- A. `f(1, 2, 3, 4)`
- B. `f(y=1, x=2)` **(correct)**
- C. `f(1)`
- D. `f(1, 2)` **(correct)**

**Solution:** `x` and `y` are required, and z is optional. Keyword arguments can come in any order. `f(1)` is missing y, and `f(1, 2, 3, 4)` has too many arguments.

### Question 33 (Block 4)

What is the output of the following code?

```python
def r(n):
    if n == 0:
        return 0
    return n + r(n - 1)

print(r(4))
```

- A. `6`
- B. `4`
- C. `10` **(correct)**
- D. `24`

**Solution:** The function adds n to the result for n - 1. For 4 that is 4 + 3 + 2 + 1 + 0, which is 10.

### Question 34 (Block 4)

What is the output of the following code?

```python
def chk(v):
    if v < 0:
        raise ValueError("neg")
    return v

try:
    chk(-1)
except ValueError as e:
    print("caught", e)
```

- A. `caught neg` **(correct)**
- B. `caught`
- C. `neg`
- D. `ValueError: neg`

**Solution:** `raise` creates a ValueError with the message neg. The `except` block catches it and prints the message with `e`.

### Question 35 (Block 4)

What is the output of the following code?

```python
def add(items):
    items.append(0)
    items = [9]
    return items

data = [1]
r = add(data)
print(data, r)
```

- A. `[1, 0] [9]` **(correct)**
- B. `[1] [9]`
- C. `[9] [9]`
- D. `[1, 0] [1, 0]`

**Solution:** `append` changes the list that the caller passed in. The line `items = [9]` then points the local name at a new list. The function returns that new list.
