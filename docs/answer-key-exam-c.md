# Exam C - Answer Key and Solutions

Hoodtronics LLC — Indianapolis, IN

Pass mark: 70 percent. Multi-select questions are scored all-or-nothing.

Study more with the Python Institute's courses and practice tests on Edube: https://edube.org/

## Quick key

| Q | Answer |
|---|---|
| 1 | B |
| 2 | A |
| 3 | B, D |
| 4 | B |
| 5 | B |
| 6 | D |
| 7 | B |
| 8 | C |
| 9 | D |
| 10 | D |
| 11 | C |
| 12 | A |
| 13 | C |
| 14 | C |
| 15 | C |
| 16 | A |
| 17 | B |
| 18 | B |
| 19 | C |
| 20 | A |
| 21 | C |
| 22 | C |
| 23 | C |
| 24 | D |
| 25 | D |
| 26 | B |
| 27 | D |
| 28 | C |
| 29 | A, D |
| 30 | A |
| 31 | A |
| 32 | B |
| 33 | D |
| 34 | A |
| 35 | C |

## Solutions

### Question 1 (Block 1)

What is the output of the following code?

```python
print("A", end="")
print("B", "C", sep="/")
```

- A. `A/B/C`
- B. `AB/C` **(correct)**
- C. `A B/C`
- D. `AB C`

**Solution:** The first print ends with an empty string, so no newline follows. The second print joins B and C with a slash.

### Question 2 (Block 1)

What is the output if the user enters two lines containing `4` and `5` respectively?

```python
x = input()
y = input()
print(x + y)
```

- A. `45` **(correct)**
- B. `4 5`
- C. `9`
- D. `TypeError`

**Solution:** `input()` always returns text. Adding two strings joins them, so the result is 45.

### Question 3 (Block 1)

Which of the following variable names are legal? (Select two answers)

- A. `while`
- B. `_count` **(correct)**
- C. `9lives`
- D. `max_value` **(correct)**

**Solution:** `while` is a reserved word. A name cannot start with a digit. `_count` and `max_value` follow the naming rules.

### Question 4 (Block 1)

What is the output of the following code?

```python
print(7 / 2, 7 // 2, -7 // 2)
```

- A. `3.5 4 -4`
- B. `3.5 3 -4` **(correct)**
- C. `3 3 -3`
- D. `3.5 3 -3`

**Solution:** `/` always gives a float, so 7 / 2 is 3.5. `//` rounds down. That makes 7 // 2 equal to 3, and -7 // 2 equal to -4.

### Question 5 (Block 1)

What is the output of the following code?

```python
print(2 ** 3 ** 2)
```

- A. `16`
- B. `512` **(correct)**
- C. `36`
- D. `64`

**Solution:** The `**` operator groups from the right. So 3 ** 2 is evaluated first and gives 9. Then 2 ** 9 is 512.

### Question 6 (Block 1)

What is the output of the following code?

```python
print(10 % 4, 4 % 10, 9 % 3)
```

- A. `2 0 0`
- B. `1 4 0`
- C. `2 4 3`
- D. `2 4 0` **(correct)**

**Solution:** `%` gives the remainder. 10 divided by 4 leaves 2. 4 is smaller than 10, so the remainder is 4. 9 divides by 3 exactly, so the remainder is 0.

### Question 7 (Block 2)

What is the output of the following code?

```python
i = 0
while i < 5:
    i += 1
    if i == 3:
        break
else:
    print("done")
print(i)
```

- A. `done 5`
- B. `3` **(correct)**
- C. `5`
- D. `done 3`

**Solution:** When i reaches 3, the `break` runs. The `else` of a loop is skipped after a `break`. Only the last print runs, and it shows 3.

### Question 8 (Block 2)

What is the output of the following code?

```python
for n in [1, 2, 3]:
    if n == 5:
        break
else:
    print("none")
print(n)
```

- A. `none 1`
- B. `none`
- C. `none 3` **(correct)**
- D. `3`

**Solution:** The value 5 is never in the list, so the `break` never runs. The `else` block runs and prints none. The variable n keeps its last value, 3.

### Question 9 (Block 2)

What is the output of the following code?

```python
n = 0
for i in range(3):
    for j in range(i, 3):
        n += 1
print(n)
```

- A. `9`
- B. `3`
- C. `5`
- D. `6` **(correct)**

**Solution:** The inner loop runs 3 times for i = 0, 2 times for i = 1, and once for i = 2. That is 3 + 2 + 1 = 6.

### Question 10 (Block 2)

What is the output of the following code?

```python
print(list(range(1, 10, 3)))
```

- A. `[1, 4, 7, 10]`
- B. `[4, 7, 10]`
- C. `[1, 3, 6, 9]`
- D. `[1, 4, 7]` **(correct)**

**Solution:** The range starts at 1 and adds 3 each time. The next value, 10, equals the stop value. The stop value is never included.

### Question 11 (Block 2)

What is the output of the following code?

```python
score = 85
if score >= 70:
    print("pass", end=" ")
if score >= 90:
    print("top", end=" ")
else:
    print("not top", end=" ")
```

- A. `pass top`
- B. `not top`
- C. `pass not top` **(correct)**
- D. `pass`

**Solution:** The first `if` is true, so pass prints. The second `if` is false, so its `else` runs. That prints not top.

### Question 12 (Block 2)

What is the output of the following code?

```python
for i in range(3):
    pass
print(i)
```

- A. `2` **(correct)**
- B. `3`
- C. `NameError`
- D. `0`

**Solution:** After the loop ends, the loop variable keeps its last value. `range(3)` produces 0, 1 and 2. So i is 2.

### Question 13 (Block 2)

What is the output of the following code?

```python
count = 0
while True:
    count += 2
    if count > 7:
        break
print(count)
```

- A. `6`
- B. `7`
- C. `8` **(correct)**
- D. `10`

**Solution:** count goes 2, 4, 6, 8. At 8 the test 8 > 7 is true, so the `break` runs. The last value, 8, is printed.

### Question 14 (Block 2)

How many stars does the following code send to the console?

```python
for i in range(1, 4):
    print("*" * i)
```

- A. `zero`
- B. `three`
- C. `six` **(correct)**
- D. `nine`

**Solution:** The first pass prints one star. The second prints two and the third prints three. That is 1 + 2 + 3 = 6 stars.

### Question 15 (Block 2)

Which of the following snippets never finishes?

- A.

  ```python
  while 3 < 2:
      pass
  ```
- B.

  ```python
  for c in "abc":
      pass
  ```
- C. **(correct)**

  ```python
  n = 4
  while n > 0:
      n += 1
  ```
- D.

  ```python
  n = 4
  while n > 0:
      n -= 1
  ```

**Solution:** In the first snippet n only grows, so `n > 0` stays true forever. In the others the test turns false, the test is false at the start, or the sequence runs out.

### Question 16 (Block 2)

What is the output of the following code?

```python
total = 0
for ch in "aab":
    if ch == "a":
        total += 2
    else:
        total += 5
print(total)
```

- A. `9` **(correct)**
- B. `5`
- C. `12`
- D. `7`

**Solution:** Each letter a adds 2 and the letter b adds 5. The letters a, a and b give 2 + 2 + 5, which is 9.

### Question 17 (Block 3)

What is the output of the following code?

```python
lst = [1, 2, 3, 4]
lst.pop()
lst.pop(0)
print(lst)
```

- A. `[2, 3, 4]`
- B. `[2, 3]` **(correct)**
- C. `[1, 2]`
- D. `[3, 4]`

**Solution:** `pop()` with no argument removes the last item, 4. `pop(0)` removes the first item, 1. The list left is [2, 3].

### Question 18 (Block 3)

What is the output of the following code?

```python
a = [1, 2]
b = a[:]
b.append(3)
c = b
c.append(4)
print(a, b)
```

- A. `[1, 2] [1, 2, 3]`
- B. `[1, 2] [1, 2, 3, 4]` **(correct)**
- C. `[1, 2, 3] [1, 2, 3, 4]`
- D. `[1, 2, 3, 4] [1, 2, 3, 4]`

**Solution:** `a[:]` makes a separate copy, so `b` is not linked to `a`. `c = b` is only a second name for `b`. Both appends reach the same list.

### Question 19 (Block 3)

Which snippet raises a TypeError because strings cannot be changed?

- A.

  ```python
  s = "abc"
  print(s.upper())
  ```
- B.

  ```python
  s = "abc"
  print(s + "d")
  ```
- C. **(correct)**

  ```python
  s = "abc"
  s[0] = "x"
  ```
- D.

  ```python
  s = "abc"
  print(s[0])
  ```

**Solution:** A string is immutable. Assigning to one of its characters raises TypeError. Reading, joining and `upper()` all build new values without changing the original.

### Question 20 (Block 3)

What is the output of the following code?

```python
d = {"a": {"b": 5}}
print(d["a"]["b"] + 1)
```

- A. `6` **(correct)**
- B. `5`
- C. `{'b': 5}`
- D. `1`

**Solution:** The first lookup, `d["a"]`, gives the inner dictionary. The second lookup gives 5. Adding 1 makes 6.

### Question 21 (Block 3)

What is the output of the following code?

```python
d = {"x": 1, "y": 2}
for k, v in d.items():
    print(k, v, end=" ")
```

- A. `x y`
- B. `x y 1 2`
- C. `x 1 y 2` **(correct)**
- D. `1 x 2 y`

**Solution:** `items()` gives one key and value pair per pass. Each pass prints its key, then its value. The pairs come out in the order they were added.

### Question 22 (Block 3)

What is the output of the following code?

```python
s = "python"
print(s[1:4], s[-1])
```

- A. `yth o`
- B. `pyth n`
- C. `yth n` **(correct)**
- D. `ytho n`

**Solution:** The slice `s[1:4]` takes positions 1, 2 and 3, which are y, t and h. The index -1 is the last letter, n.

### Question 23 (Block 3)

What is the output of the following code?

```python
lst = [5, 3, 8]
print(sorted(lst), lst)
```

- A. `None [3, 5, 8]`
- B. `[5, 3, 8] [3, 5, 8]`
- C. `[3, 5, 8] [5, 3, 8]` **(correct)**
- D. `[3, 5, 8] [3, 5, 8]`

**Solution:** `sorted()` returns a new sorted list. It leaves the original list unchanged.

### Question 24 (Block 3)

What is the output of the following code?

```python
t = (4, 5, 6)
a, b, c = t
print(c, a)
```

- A. `4 6`
- B. `5 6`
- C. `6 5`
- D. `6 4` **(correct)**

**Solution:** Unpacking matches the names to the items by position. So a is 4, b is 5 and c is 6. The print shows c first, then a.

### Question 25 (Block 3)

What is the output of the following code?

```python
d = {"a": 1}
print(d.pop("z", 0), d)
```

- A. `0 {}`
- B. `None {'a': 1}`
- C. `1 {}`
- D. `0 {'a': 1}` **(correct)**

**Solution:** The key "z" is missing, so `pop` returns its default value, 0. It does not raise an error, and the dictionary is unchanged.

### Question 26 (Block 4)

What is the output of the following code?

```python
def tag(t, m="*"):
    return m + t + m

print(tag("go"), tag("go", "#"))
```

- A. `go go`
- B. `*go* #go#` **(correct)**
- C. `*go* *go*`
- D. `#go# #go#`

**Solution:** The first call leaves out m, so it uses the default "*". The second call passes "#" in its place.

### Question 27 (Block 4)

What is the output of the following code?

```python
def add(a, b):
    s = a + b

print(add(1, 2))
```

- A. `An error is raised`
- B. `3`
- C. `0`
- D. `None` **(correct)**

**Solution:** The function calculates a sum but never uses `return`. A function without `return` gives back None.

### Question 28 (Block 4)

What is the output of the following code?

```python
def f():
    print("hi")
    return 5

x = f()
print(x + 1)
```

- A. `hi None`
- B. `6`
- C. `hi 6` **(correct)**
- D. `hi 5`

**Solution:** Calling `f()` prints hi and returns 5. Then x + 1 is 6.

### Question 29 (Block 4)

Which of the following calls raise a TypeError? (Select two answers)

```python
def box(w, h, d=1):
    return w * h * d
```

- A. `box(1, 2, 3, 4)` **(correct)**
- B. `box(d=3, w=1, h=2)`
- C. `box(1, 2)`
- D. `box(1)` **(correct)**

**Solution:** `w` and `h` are required, so `box(1)` is missing `h`. `box(1, 2, 3, 4)` gives one value too many. The other two calls are valid.

### Question 30 (Block 4)

What is the output of the following code?

```python
x = 1

def f():
    x = 2
    return x

print(f(), x)
```

- A. `2 1` **(correct)**
- B. `1 2`
- C. `2 2`
- D. `1 1`

**Solution:** The assignment inside `f` creates a new local x. The global x stays 1. So the call returns 2 and the global prints 1.

### Question 31 (Block 4)

What is the output of the following code?

```python
try:
    d = {}
    print(d["k"])
except KeyError:
    print("K")
except Exception:
    print("E")
```

- A. `K` **(correct)**
- B. `K E`
- C. `KeyError`
- D. `E`

**Solution:** A missing key raises KeyError. The first matching `except` runs, and only one block runs.

### Question 32 (Block 4)

What is the output of the following code?

```python
try:
    print([][0])
except LookupError:
    print("L")
except IndexError:
    print("I")
```

- A. `L I`
- B. `L` **(correct)**
- C. `I`
- D. `The program crashes`

**Solution:** IndexError is a kind of LookupError. The first `except` that matches runs, so L prints. The second block is never reached.

### Question 33 (Block 4)

What is the output of the following code?

```python
for n in [1, 0, 2]:
    try:
        print(6 // n, end=" ")
    except ZeroDivisionError:
        print("x", end=" ")
```

- A. `x 6 3`
- B. `6 3`
- C. `6 x`
- D. `6 x 3` **(correct)**

**Solution:** 6 // 1 gives 6. For n = 0 the division raises ZeroDivisionError, so x prints. Then 6 // 2 gives 3.

### Question 34 (Block 4)

What is the output of the following code?

```python
def down(n):
    if n == 0:
        return
    print(n, end=" ")
    down(n - 1)

down(3)
```

- A. `3 2 1` **(correct)**
- B. `1 2 3`
- C. `0 1 2 3`
- D. `3 2 1 0`

**Solution:** The print runs before the recursive call, so the numbers appear going down. When n reaches 0 the function returns without printing.

### Question 35 (Block 4)

What is the output of the following code?

```python
def f(a, b=2):
    return a * b

print(f(b=3, a=4))
```

- A. `6`
- B. `TypeError`
- C. `12` **(correct)**
- D. `8`

**Solution:** Keyword arguments match by name, so a is 4 and b is 3. The product is 12.
