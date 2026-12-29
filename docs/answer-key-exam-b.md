# Exam B - Answer Key and Solutions

Hoodtronics LLC — Indianapolis, IN

Pass mark: 70 percent. Multi-select questions are scored all-or-nothing.

Study more with the Python Institute's courses and practice tests on Edube: https://edube.org/

## Quick key

| Q | Answer |
|---|---|
| 1 | C |
| 2 | A |
| 3 | C, D |
| 4 | C |
| 5 | A |
| 6 | A |
| 7 | C |
| 8 | A |
| 9 | A |
| 10 | C |
| 11 | B |
| 12 | D |
| 13 | A |
| 14 | B |
| 15 | D |
| 16 | B |
| 17 | A |
| 18 | A |
| 19 | C, D |
| 20 | A |
| 21 | B |
| 22 | A |
| 23 | D |
| 24 | C |
| 25 | D |
| 26 | B |
| 27 | D |
| 28 | D |
| 29 | B |
| 30 | B |
| 31 | B |
| 32 | C |
| 33 | B |
| 34 | A, C |
| 35 | A |

## Solutions

### Question 1 (Block 1)

What is the output of the following code?

```python
print("one", end="-")
print("two")
```

- A. `one two`
- B. `one-`
- C. `one-two` **(correct)**
- D. `one - two`

**Solution:** `end="-"` replaces the newline after one. The next print starts right after the dash. The output is one-two.

### Question 2 (Block 1)

What is the output if the user enters two lines containing `9` and `2` respectively?

```python
a = int(input())
b = int(input())
print(a // b, a % b)
```

- A. `4 1` **(correct)**
- B. `4.5 1`
- C. `4 0`
- D. `4.5 0.5`

**Solution:** `//` gives the whole-number quotient: 9 // 2 is 4. `%` gives the remainder, which is 1.

### Question 3 (Block 1)

Which of the following variable names are illegal? (Select two answers)

- A. `_lambda`
- B. `Class`
- C. `lambda` **(correct)**
- D. `class` **(correct)**

**Solution:** `class` and `lambda` are reserved keywords. `Class` differs by one capital letter, so it is legal. `_lambda` is a normal name.

### Question 4 (Block 1)

What is the output of the following code?

```python
print(2 + 3 * 4 ** 2 // 8)
```

- A. `20`
- B. `10`
- C. `8` **(correct)**
- D. `6`

**Solution:** `**` goes first: 4 ** 2 is 16. Then `*` and `//` go left to right: 3 * 16 is 48, and 48 // 8 is 6. Finally 2 + 6 is 8.

### Question 5 (Block 1)

What is the output of the following code?

```python
print(not (4 < 2) and (5 != 5 or 3 >= 3))
```

- A. `True` **(correct)**
- B. `False`
- C. `SyntaxError`
- D. `None`

**Solution:** `4 < 2` is False, so `not` turns it into True. In the brackets, `5 != 5` is False and `3 >= 3` is True. So the `or` gives True, and True and True is True.

### Question 6 (Block 1)

What is the output of the following code?

```python
x = 7
x -= 2
x *= 3
x //= 4
print(x)
```

- A. `3` **(correct)**
- B. `3.75`
- C. `15`
- D. `4`

**Solution:** The steps are 7 - 2 = 5, then 5 * 3 = 15, then 15 // 4 = 3. Floor division keeps only the whole part.

### Question 7 (Block 2)

What is the output of the following code?

```python
k = 0
while k < 5:
    k += 2
    if k == 4:
        break
else:
    print("else")
print(k)
```

- A. `6`
- B. `else 6`
- C. `4` **(correct)**
- D. `else 4`

**Solution:** k goes 2, then 4. At 4 the `break` fires, so the `else` block is skipped. The final print shows 4.

### Question 8 (Block 2)

What is the output of the following code?

```python
for i in range(3):
    pass
else:
    print("end", i)
```

- A. `end 2` **(correct)**
- B. `Nothing is printed`
- C. `end 3`
- D. `end 0`

**Solution:** The loop finishes without a `break`, so the `else` block runs. After the loop, i still holds its last value, 2.

### Question 9 (Block 2)

What is the output of the following code?

```python
total = 0
for i in range(1, 8):
    if i % 3 == 0:
        continue
    total += i
print(total)
```

- A. `19` **(correct)**
- B. `28`
- C. `16`
- D. `12`

**Solution:** The values 3 and 6 are skipped by `continue`. The total is 1 + 2 + 4 + 5 + 7, which is 19.

### Question 10 (Block 2)

What is the output of the following code?

```python
print(list(range(-2, 3)))
```

- A. `[-2, -1, 0, 1, 2, 3]`
- B. `[]`
- C. `[-2, -1, 0, 1, 2]` **(correct)**
- D. `[-1, 0, 1, 2]`

**Solution:** The range starts at -2 and stops before 3. So the list holds -2 up to 2.

### Question 11 (Block 2)

How many x characters does the following code send to the console?

```python
for a in range(4):
    for b in range(4):
        if a < b:
            print("x", end="")
```

- A. `four`
- B. `six` **(correct)**
- C. `ten`
- D. `sixteen`

**Solution:** Count the pairs where a is less than b. They are (0,1) (0,2) (0,3) (1,2) (1,3) and (2,3). That makes six.

### Question 12 (Block 2)

What is the output of the following code?

```python
n = 7
if n > 5:
    print("A", end=" ")
if n > 3:
    print("B", end=" ")
else:
    print("C", end=" ")
```

- A. `B`
- B. `A B C`
- C. `A`
- D. `A B` **(correct)**

**Solution:** The two `if` statements are separate. The first prints A. The second test is true, so B prints and its `else` is skipped.

### Question 13 (Block 2)

How many stars does the following code send to the console?

```python
for i in range(5, 0, 2):
    print("*", end="")
```

- A. `zero` **(correct)**
- B. `two`
- C. `three`
- D. `five`

**Solution:** The step is +2, so counting up from 5 can never reach 0. The range is empty and the loop body never runs.

### Question 14 (Block 2)

What is the output of the following code?

```python
n = 10
while n > 4:
    n -= 3
print(n)
```

- A. `7`
- B. `4` **(correct)**
- C. `10`
- D. `1`

**Solution:** n goes 10, 7, 4. At 4 the test 4 > 4 fails and the loop ends. The print sits after the loop, so it shows 4 once.

### Question 15 (Block 2)

What is the output of the following code?

```python
x = 0
while x < 3:
    x += 1
    print(x, end="")
```

- A. `012`
- B. `321`
- C. `0123`
- D. `123` **(correct)**

**Solution:** The print is inside the loop. x becomes 1, 2 and 3, and each value is printed on the same line.

### Question 16 (Block 2)

Which of the following loops runs forever?

- A.

  ```python
  for i in range(3):
      pass
  ```
- B. **(correct)**

  ```python
  i = 5
  while i > 0:
      i += 1
  ```
- C.

  ```python
  i = 0
  while i < 3:
      i += 1
  ```
- D.

  ```python
  i = 0
  while i != 3:
      i += 1
  ```

**Solution:** In the second loop, i starts at 5 and only grows. The test `i > 0` stays true forever. The other loops all reach their end.

### Question 17 (Block 3)

What is the output of the following code?

```python
s = [5, 6, 7, 8, 9]
print(s[:-2])
```

- A. `[5, 6, 7]` **(correct)**
- B. `[7, 8, 9]`
- C. `[5, 6, 7, 8]`
- D. `[6, 7, 8]`

**Solution:** A stop of -2 chops the last two items. That leaves 5, 6 and 7.

### Question 18 (Block 3)

What is the output of the following code?

```python
lst = [4, 2, 9]
lst.pop()
lst.append(1)
lst.sort()
print(lst)
```

- A. `[1, 2, 4]` **(correct)**
- B. `[1, 2, 4, 9]`
- C. `[1, 2, 9]`
- D. `[4, 2, 1]`

**Solution:** `pop()` removes the last item, 9. Append 1 gives [4, 2, 1]. Sort gives [1, 2, 4].

### Question 19 (Block 3)

Which of the following sentences are true about the code? (Select two answers)

```python
x = [1, 2, 3]
y = x
y[0] = 9
```

- A. `x and y are different lists`
- B. `x is still [1, 2, 3]`
- C. `y refers to the same list as x` **(correct)**
- D. `x[0] is now 9` **(correct)**

**Solution:** `y = x` gives one list a second name. Changing `y[0]` changes that one shared list. So x[0] is also 9.

### Question 20 (Block 3)

What is the output of the following code?

```python
t = (4, 8, 15)
print(t[1:], t.index(15), t.count(4))
```

- A. `(8, 15) 2 1` **(correct)**
- B. `(4, 8) 2 1`
- C. `(8, 15) 15 1`
- D. `[8, 15] 2 1`

**Solution:** The slice `t[1:]` starts at index 1 and gives (8, 15). `index(15)` returns the position, 2. `count(4)` returns 1.

### Question 21 (Block 3)

What is the output of the following code?

```python
d = {"a": 1}
d.update({"b": 2})
d.pop("a")
print(d)
```

- A. `{'a': 1, 'b': 2}`
- B. `{'b': 2}` **(correct)**
- C. `{}`
- D. `{'a': 1}`

**Solution:** `update` adds the key b. `pop("a")` removes the key a. Only {'b': 2} is left.

### Question 22 (Block 3)

What is the output of the following code?

```python
d = {"p": 3, "q": 1}
for k in d:
    print(k, end="")
```

- A. `pq` **(correct)**
- B. `31`
- C. `qp`
- D. `('p', 'q')`

**Solution:** Looping over a dictionary gives its keys, in the order they were added. The keys are p and q.

### Question 23 (Block 3)

What happens when the following code runs?

```python
lst = [1, 2]
print(lst[5])
```

- A. `ValueError`
- B. `None is printed`
- C. `KeyError`
- D. `IndexError` **(correct)**

**Solution:** Square brackets on a list with a missing position raise IndexError. The list has only positions 0 and 1.

### Question 24 (Block 3)

What is the output of the following code?

```python
m = [[1, 2], [3, 4]]
print(m[1][0] + m[0][1])
```

- A. `4`
- B. `7`
- C. `5` **(correct)**
- D. `3`

**Solution:** `m[1][0]` is 3. `m[0][1]` is 2. The sum is 5.

### Question 25 (Block 3)

What is the output of the following code?

```python
print(sum([i for i in range(5) if i % 2 == 0]))
```

- A. `10`
- B. `4`
- C. `0`
- D. `6` **(correct)**

**Solution:** The comprehension keeps 0, 2 and 4. Their sum is 6.

### Question 26 (Block 4)

What is the output of the following code?

```python
def greet(name, punct="!"):
    return name + punct

print(greet("Al"), greet("Bo", "?"))
```

- A. `Al Bo`
- B. `Al! Bo?` **(correct)**
- C. `TypeError`
- D. `Al!? Bo?`

**Solution:** The first call uses the default "!". The second call passes "?". The two results are joined by a space.

### Question 27 (Block 4)

What is the output of the following code?

```python
def f(a, b=2, c=3):
    return a * b + c

print(f(2, c=1))
```

- A. `TypeError`
- B. `7`
- C. `8`
- D. `5` **(correct)**

**Solution:** `a` is 2, `b` keeps its default 2, and `c` is 1. So 2 * 2 + 1 is 5.

### Question 28 (Block 4)

What is the output of the following code?

```python
def sq(x):
    print(x * x)

v = sq(3)
print(v)
```

- A. `None`
- B. `9`
- C. `9 9`
- D. `9 None` **(correct)**

**Solution:** `sq(3)` prints 9. It has no `return`, so `v` is None. The second print shows None.

### Question 29 (Block 4)

What is the output of the following code?

```python
count = 0

def inc():
    global count
    count += 1

inc()
inc()
print(count)
```

- A. `1`
- B. `2` **(correct)**
- C. `0`
- D. `UnboundLocalError`

**Solution:** `global count` lets the function change the outer variable. Two calls raise it from 0 to 2.

### Question 30 (Block 4)

What is the output of the following code?

```python
def f(n):
    if n < 2:
        return n
    return f(n - 1) + f(n - 2)

print(f(6))
```

- A. `5`
- B. `8` **(correct)**
- C. `6`
- D. `13`

**Solution:** This function follows the Fibonacci pattern: 0, 1, 1, 2, 3, 5, 8. So f(6) is 8.

### Question 31 (Block 4)

What happens when the following code runs?

```python
def f(a, b):
    return a + b

print(f(1))
```

- A. `NameError`
- B. `TypeError` **(correct)**
- C. `ValueError`
- D. `1`

**Solution:** The function needs two arguments. Passing only one raises TypeError, because the value for `b` is missing.

### Question 32 (Block 4)

What is the output of the following code?

```python
try:
    x = [1][3]
except ValueError:
    print("V")
except IndexError:
    print("I")
```

- A. `V`
- B. `V I`
- C. `I` **(correct)**
- D. `The program crashes with IndexError`

**Solution:** The error is IndexError. The first `except` expects ValueError, so it is skipped. The second one matches and prints I.

### Question 33 (Block 4)

What is the output of the following code?

```python
for d in [2, 0, 5]:
    try:
        print(10 // d, end=" ")
    except ZeroDivisionError:
        print("x", end=" ")
```

- A. `5`
- B. `5 x 2` **(correct)**
- C. `5 2`
- D. `ZeroDivisionError`

**Solution:** 10 // 2 gives 5, which prints. d = 0 raises ZeroDivisionError, so x prints. Then 10 // 5 gives 2.

### Question 34 (Block 4)

Which of the following calls are valid? (Select two answers)

```python
def f(x, y=0):
    return x + y
```

- A. `f(1)` **(correct)**
- B. `f(1, 2, 3)`
- C. `f(y=2, x=3)` **(correct)**
- D. `f()`

**Solution:** `x` has no default, so it is required. `f(1)` and `f(y=2, x=3)` both supply it. `f()` is missing x, and `f(1, 2, 3)` has too many arguments.

### Question 35 (Block 4)

What is the output of the following code?

```python
def f(lst):
    lst.append(1)

data = [0]
f(data)
print(data)
```

- A. `[0, 1]` **(correct)**
- B. `[1]`
- C. `[0]`
- D. `None`

**Solution:** A list passed to a function is not copied. The function changes the same list object. So `data` becomes [0, 1].
