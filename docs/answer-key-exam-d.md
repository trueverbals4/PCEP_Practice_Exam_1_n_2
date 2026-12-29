# Exam D - Answer Key and Solutions

Hoodtronics LLC — Indianapolis, IN

Pass mark: 70 percent. Multi-select questions are scored all-or-nothing.

Study more with the Python Institute's courses and practice tests on Edube: https://edube.org/

## Quick key

| Q | Answer |
|---|---|
| 1 | B |
| 2 | B |
| 3 | A, D |
| 4 | A |
| 5 | D |
| 6 | B |
| 7 | C |
| 8 | B |
| 9 | D |
| 10 | A |
| 11 | C |
| 12 | D |
| 13 | C |
| 14 | D |
| 15 | C |
| 16 | D |
| 17 | D |
| 18 | C |
| 19 | B |
| 20 | B |
| 21 | C |
| 22 | D |
| 23 | B |
| 24 | B |
| 25 | C |
| 26 | B |
| 27 | D |
| 28 | A |
| 29 | A, D |
| 30 | C |
| 31 | A |
| 32 | B |
| 33 | C |
| 34 | B |
| 35 | C |

## Solutions

### Question 1 (Block 1)

What is the output of the following code?

```python
print("a", "b", sep="-")
print("c", "d", sep="", end="!")
```

- A. `a-b c d!`
- B. `a-b cd!` **(correct)**
- C. `a b cd!`
- D. `a-b cd !`

**Solution:** The first print joins a and b with a hyphen. The second print uses an empty separator, so cd stays joined. Its `end` adds an exclamation mark.

### Question 2 (Block 1)

What is the output if the user enters two lines containing `3` and `4` respectively?

```python
a = input()
b = input()
print(int(a) + int(b), a + b)
```

- A. `34 34`
- B. `7 34` **(correct)**
- C. `34 7`
- D. `7 7`

**Solution:** `int()` turns the text into numbers, so adding them gives 7. Adding the original strings joins them into 34.

### Question 3 (Block 1)

Which of the following variable names are illegal? (Select two answers)

- A. `total$` **(correct)**
- B. `x2`
- C. `_a`
- D. `My Var` **(correct)**

**Solution:** A name cannot contain a dollar sign or a space. `_a` and `x2` are legal.

### Question 4 (Block 1)

What is the output of the following code?

```python
print(9 // 2, 9 % 2, 9 / 2)
```

- A. `4 1 4.5` **(correct)**
- B. `4 1 4`
- C. `5 1 4.5`
- D. `4.5 1 4`

**Solution:** `//` rounds down, so 9 // 2 is 4. `%` gives the remainder, 1. `/` keeps the fraction, so 9 / 2 is 4.5.

### Question 5 (Block 1)

What is the output of the following code?

```python
x = 4
print(x > 2 and x < 6, x < 2 or x > 6, not x == 4)
```

- A. `False False True`
- B. `True True False`
- C. `True False True`
- D. `True False False` **(correct)**

**Solution:** x is 4, so `x > 2 and x < 6` is True. `x < 2 or x > 6` is False. `not x == 4` turns True into False.

### Question 6 (Block 1)

What is the output of the following code?

```python
print(6 & 3, 6 | 3, 6 ^ 3, 1 << 3)
```

- A. `2 7 5 3`
- B. `2 7 5 8` **(correct)**
- C. `3 7 5 8`
- D. `2 7 4 8`

**Solution:** 6 is 110 and 3 is 011 in binary. AND gives 010, which is 2. OR gives 111, which is 7. XOR gives 101, which is 5. `1 << 3` shifts the 1 left three places, giving 8.

### Question 7 (Block 2)

What is the output of the following code?

```python
for i in range(4):
    if i == 2:
        continue
    print(i, end="")
```

- A. `01`
- B. `0123`
- C. `013` **(correct)**
- D. `03`

**Solution:** `continue` skips the print when i is 2. So the digits 0, 1 and 3 appear.

### Question 8 (Block 2)

What is the output of the following code?

```python
n = 1
while n < 10:
    n += 4
print(n)
```

- A. `9`
- B. `13` **(correct)**
- C. `10`
- D. `5`

**Solution:** n goes 1, 5, 9, 13. At 9 the test 9 < 10 is true, so n becomes 13. Then the test fails, and 13 is printed.

### Question 9 (Block 2)

What is the output of the following code?

```python
for x in [2, 4, 6]:
    if x % 3 == 0:
        break
else:
    print("nope")
print(x)
```

- A. `nope 2`
- B. `nope 6`
- C. `4`
- D. `6` **(correct)**

**Solution:** The value 6 is divisible by 3, so the `break` runs. The `else` block is skipped. The variable x still holds 6.

### Question 10 (Block 2)

What is the output of the following code?

```python
print(list(range(2, 11, 4)))
```

- A. `[2, 6, 10]` **(correct)**
- B. `[6, 10]`
- C. `[2, 6]`
- D. `[2, 6, 10, 14]`

**Solution:** The range starts at 2 and adds 4 each time. The next value, 14, is past the stop value 11.

### Question 11 (Block 2)

How many hash signs does the following code send to the console?

```python
for i in range(4):
    for j in range(i):
        print("#", end="")
```

- A. `zero`
- B. `three`
- C. `six` **(correct)**
- D. `ten`

**Solution:** The inner loop runs 0, 1, 2 and 3 times. That is 0 + 1 + 2 + 3 = 6 hash signs.

### Question 12 (Block 2)

What is the output of the following code?

```python
t = 20
if t < 10:
    print("cold")
elif t < 20:
    print("mild")
elif t < 30:
    print("warm")
else:
    print("hot")
```

- A. `mild`
- B. `cold`
- C. `hot`
- D. `warm` **(correct)**

**Solution:** 20 is not below 10 and not below 20, so the first two tests fail. 20 is below 30, so warm prints.

### Question 13 (Block 2)

What is the output of the following code?

```python
for i in range(3):
    for j in range(3):
        if j == 1:
            break
        print(i, j, end=" ")
```

- A. `0 0 0 1 1 0`
- B. `0 0 1 0`
- C. `0 0 1 0 2 0` **(correct)**
- D. `0 0 0 1 0 2`

**Solution:** The `break` leaves only the inner loop. Each outer pass prints once, when j is 0. So the output is the pairs 0 0, 1 0 and 2 0.

### Question 14 (Block 2)

What is the output of the following code?

```python
k = 3
while k:
    k -= 1
else:
    print("ok", k)
```

- A. `ok 3`
- B. `Nothing is printed`
- C. `ok -1`
- D. `ok 0` **(correct)**

**Solution:** The number 0 counts as false, so the loop stops when k reaches 0. There was no `break`, so the `else` block prints ok 0.

### Question 15 (Block 2)

Which of the following loops never ends?

- A.

  ```python
  n = 0
  while n < 10:
      n += 2
  ```
- B.

  ```python
  for ch in "abc":
      pass
  ```
- C. **(correct)**

  ```python
  n = 1
  while n != 10:
      n += 2
  ```
- D.

  ```python
  while 0:
      pass
  ```

**Solution:** In the first loop n takes the values 1, 3, 5, and so on. It never equals 10, so the loop never stops.

### Question 16 (Block 2)

What does the `pass` statement do?

- A. `It leaves the loop completely`
- B. `It ends the program`
- C. `It skips the rest of the current loop pass`
- D. `It does nothing and works as a placeholder` **(correct)**

**Solution:** `pass` is an empty statement. It lets you write a block with no code yet. `continue` and `break` are the statements that change a loop.

### Question 17 (Block 3)

What is the output of the following code?

```python
lst = [1, 2, 3]
lst.insert(0, 9)
lst.pop()
print(lst)
```

- A. `[1, 2, 3]`
- B. `[9, 1, 2, 3]`
- C. `[1, 2]`
- D. `[9, 1, 2]` **(correct)**

**Solution:** `insert(0, 9)` puts 9 at the front, giving [9, 1, 2, 3]. `pop()` then removes the last item, 3.

### Question 18 (Block 3)

What is the output of the following code?

```python
x = [1, 2]
y = x
y = [7]
print(x, y)
```

- A. `[7] [7]`
- B. `[1, 2] [1, 2]`
- C. `[1, 2] [7]` **(correct)**
- D. `[7] [1, 2]`

**Solution:** `y = x` gives the list a second name. Then `y = [7]` moves only the name y to a new list. The name x keeps the old list.

### Question 19 (Block 3)

Which snippet raises a TypeError because tuples cannot be changed?

- A.

  ```python
  t = (1, 2)
  print(len(t))
  ```
- B. **(correct)**

  ```python
  t = (1, 2)
  t[0] = 9
  ```
- C.

  ```python
  t = (1, 2)
  print(t[0])
  ```
- D.

  ```python
  t = (1, 2)
  print(t + (3,))
  ```

**Solution:** Assigning to a tuple item raises TypeError. Reading an item, joining two tuples and taking the length are all allowed.

### Question 20 (Block 3)

What is the output of the following code?

```python
d = {"a": 1, "b": 2}
d["a"] += 5
del d["b"]
print(d)
```

- A. `{'b': 2}`
- B. `{'a': 6}` **(correct)**
- C. `{'a': 1}`
- D. `{'a': 6, 'b': 2}`

**Solution:** `d["a"] += 5` makes the value 6. `del d["b"]` removes the second pair. Only a: 6 is left.

### Question 21 (Block 3)

What is the output of the following code?

```python
d = {"m": 3, "n": 4}
print(sum(d.values()), list(d.keys()))
```

- A. `7 [3, 4]`
- B. `['m', 'n'] 7`
- C. `7 ['m', 'n']` **(correct)**
- D. `34 ['m', 'n']`

**Solution:** `values()` gives 3 and 4, and `sum` adds them to 7. `keys()` gives the keys m and n.

### Question 22 (Block 3)

What is the output of the following code?

```python
s = "hello world"
print(s.upper()[0], s.find("o"), len(s))
```

- A. `h 4 11`
- B. `H 4 10`
- C. `H 7 11`
- D. `H 4 11` **(correct)**

**Solution:** `upper()[0]` is the first capital letter, H. `find("o")` gives the first position of o, which is 4. The string has 11 characters, counting the space.

### Question 23 (Block 3)

What is the output of the following code?

```python
lst = [3, 1, 2]
print(lst.sort(), lst)
```

- A. `None [3, 1, 2]`
- B. `None [1, 2, 3]` **(correct)**
- C. `[1, 2, 3] [1, 2, 3]`
- D. `[1, 2, 3] None`

**Solution:** `sort()` changes the list in place and returns None. So the first value is None, and the list is now sorted.

### Question 24 (Block 3)

What is the output of the following code?

```python
m = [[1, 2, 3], [4, 5, 6]]
print(m[1][2], len(m), len(m[0]))
```

- A. `5 2 3`
- B. `6 2 3` **(correct)**
- C. `3 2 3`
- D. `6 3 2`

**Solution:** `m[1][2]` is the third item of the second row, which is 6. `m` holds 2 rows, and each row holds 3 items.

### Question 25 (Block 3)

What is the output of the following code?

```python
t = (1, 2, 3, 4)
print(t[::2], t[-2:])
```

- A. `(2, 4) (3, 4)`
- B. `(1, 3) (2, 3)`
- C. `(1, 3) (3, 4)` **(correct)**
- D. `(1, 2) (3, 4)`

**Solution:** A step of 2 takes every second item, starting with the first. The slice `[-2:]` takes the last two items.

### Question 26 (Block 4)

What is the output of the following code?

```python
def hi(name="you"):
    return "hi " + name

print(hi(), hi("Al"))
```

- A. `hi you Al`
- B. `hi you hi Al` **(correct)**
- C. `you hi Al`
- D. `hi hi Al`

**Solution:** The first call uses the default name "you". The second call passes "Al".

### Question 27 (Block 4)

What is the output of the following code?

```python
def inc(n):
    n += 1

x = inc(4)
print(x)
```

- A. `An error is raised`
- B. `5`
- C. `4`
- D. `None` **(correct)**

**Solution:** The function changes n but never uses `return`. So it gives back None.

### Question 28 (Block 4)

What is the output of the following code?

```python
def f(a, b):
    return a // b

print(f(7, 2), f(b=7, a=2))
```

- A. `3 0` **(correct)**
- B. `3.5 0`
- C. `3 3`
- D. `3 0.0`

**Solution:** `7 // 2` is 3. The second call uses names, so a is 2 and b is 7. Then 2 // 7 is 0.

### Question 29 (Block 4)

Which of the following calls raise a TypeError? (Select two answers)

```python
def p(a, b=1):
    return a + b
```

- A. `p()` **(correct)**
- B. `p(b=2, a=1)`
- C. `p(1)`
- D. `p(1, 2, 3)` **(correct)**

**Solution:** `a` is required, so `p()` is missing it. `p(1, 2, 3)` gives one value too many. The other two calls are valid.

### Question 30 (Block 4)

What happens when the following code runs?

```python
def f():
    y = 3

f()
print(y)
```

- A. `None`
- B. `UnboundLocalError`
- C. `NameError` **(correct)**
- D. `3`

**Solution:** The variable y exists only inside `f`. Outside the function the name is not defined, so NameError is raised.

### Question 31 (Block 4)

What is the output of the following code?

```python
try:
    print(int("5x"))
except ZeroDivisionError:
    print("Z")
except ValueError:
    print("V")
```

- A. `V` **(correct)**
- B. `The program crashes`
- C. `Z`
- D. `Z V`

**Solution:** The text "5x" is not a valid number, so `int()` raises ValueError. Only the matching `except` block runs.

### Question 32 (Block 4)

What is the output of the following code?

```python
try:
    print(1 / 0)
except ArithmeticError:
    print("A")
except ZeroDivisionError:
    print("Z")
```

- A. `Z`
- B. `A` **(correct)**
- C. `A Z`
- D. `The program crashes`

**Solution:** ZeroDivisionError is a kind of ArithmeticError. The first `except` that matches runs, so A prints.

### Question 33 (Block 4)

What is the output of the following code?

```python
def f():
    return 1, 2

r = f()
print(r, r[0])
```

- A. `1 2 1`
- B. `[1, 2] 1`
- C. `(1, 2) 1` **(correct)**
- D. `(1, 2) 2`

**Solution:** `return 1, 2` returns a tuple. Printing the tuple shows (1, 2). Item 0 is 1.

### Question 34 (Block 4)

What is the output of the following code?

```python
def up(n):
    if n == 0:
        return
    up(n - 1)
    print(n, end=" ")

up(3)
```

- A. `3 2 1`
- B. `1 2 3` **(correct)**
- C. `1 2 3 0`
- D. `0 1 2 3`

**Solution:** The print comes after the recursive call. The deepest call finishes first, so the numbers come out going up.

### Question 35 (Block 4)

What is the output of the following code?

```python
n = 1

def bump():
    global n
    n = n * 3

bump()
bump()
print(n)
```

- A. `6`
- B. `1`
- C. `9` **(correct)**
- D. `3`

**Solution:** `global n` lets the function change the outer variable. Each call triples it: 1 becomes 3, then 9.
