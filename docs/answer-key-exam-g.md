# Exam G - Answer Key and Solutions

Hoodtronics LLC — Indianapolis, IN

Pass mark: 70 percent. Multi-select questions are scored all-or-nothing.

Study more with the Python Institute's courses and practice tests on Edube: https://edube.org/

## Quick key

| Q | Answer |
|---|---|
| 1 | D |
| 2 | B |
| 3 | A, D |
| 4 | B |
| 5 | B |
| 6 | B |
| 7 | B |
| 8 | C |
| 9 | A |
| 10 | C |
| 11 | A |
| 12 | A, D |
| 13 | D |
| 14 | D |
| 15 | B |
| 16 | D |
| 17 | C |
| 18 | C |
| 19 | A |
| 20 | C |
| 21 | A |
| 22 | A, B |
| 23 | B |
| 24 | C |
| 25 | D |
| 26 | B |
| 27 | C |
| 28 | A |
| 29 | B |
| 30 | C |
| 31 | C |
| 32 | A, D |
| 33 | C |
| 34 | D |
| 35 | A |

## Solutions

### Question 1 (Block 1)

What is the output of the following code?

```python
print("x", "y", "z", sep="")
print("a", end="-")
print("b")
```

- A. `xyz a-b-`
- B. `xyz a- b`
- C. `x y z a-b`
- D. `xyz a-b` **(correct)**

**Solution:** An empty `sep` joins x, y and z with no gaps. The second print ends with a hyphen, not a newline. The third print then continues on the same line.

### Question 2 (Block 1)

What is the output if the user enters `8`?

```python
n = int(input())
print(n * 2, n ** 2, n / 2)
```

- A. `88 64 4.0`
- B. `16 64 4.0` **(correct)**
- C. `16 16 4.0`
- D. `16 64 4`

**Solution:** `int()` turns the text into the number 8. Then 8 * 2 is 16, and 8 ** 2 is 64. The `/` operator always gives a float, so 8 / 2 is 4.0.

### Question 3 (Block 1)

Which of the following variable names are legal? (Select two answers)

- A. `_1` **(correct)**
- B. `3d`
- C. `while`
- D. `total_cost` **(correct)**

**Solution:** `while` is a reserved word. A name cannot start with a digit. `total_cost` and `_1` follow the naming rules.

### Question 4 (Block 1)

What is the output of the following code?

```python
print(5 % 3 * 2, 5 % (3 * 2), 2 * 3 % 4)
```

- A. `4 5 6`
- B. `4 5 2` **(correct)**
- C. `4 2 2`
- D. `1 5 2`

**Solution:** `%` and `*` have the same priority and run from left to right. So `5 % 3 * 2` is 2 * 2, which is 4. Brackets change the order in the second one: 5 % 6 is 5. The last is 6 % 4, which is 2.

### Question 5 (Block 1)

What is the output of the following code?

```python
print(7 // 2 * 2 + 7 % 2 == 7, 7 / 2 * 2 == 7)
```

- A. `False False`
- B. `True True` **(correct)**
- C. `False True`
- D. `True False`

**Solution:** 7 // 2 is 3, so the first test is 3 * 2 + 1 == 7, which is True. 7 / 2 is 3.5, and 3.5 * 2 is 7.0, which equals 7.

### Question 6 (Block 1)

What is the output of the following code?

```python
s = "3"
t = "4"
print(s + t, int(s) + int(t), float(s) + float(t), s * int(t))
```

- A. `34 7 7 3333`
- B. `34 7 7.0 3333` **(correct)**
- C. `7 7 7.0 3333`
- D. `34 7 7.0 12`

**Solution:** Adding strings joins them, giving 34. Adding the converted numbers gives 7 and 7.0. A string times an integer repeats the string, so "3" four times is 3333.

### Question 7 (Block 2)

What is the output of the following code?

```python
for i in range(3):
    print(i * i, end=" ")
```

- A. `0 1 2`
- B. `0 1 4` **(correct)**
- C. `0 2 4`
- D. `1 4 9`

**Solution:** i takes the values 0, 1 and 2. The squares are 0, 1 and 4.

### Question 8 (Block 2)

What is the output of the following code?

```python
n = 20
while n > 5:
    n -= 6
print(n)
```

- A. `8`
- B. `-4`
- C. `2` **(correct)**
- D. `5`

**Solution:** n goes 20, 14, 8, then 2. At 8 the test `n > 5` is still true. At 2 it is false, so the loop ends and 2 prints.

### Question 9 (Block 2)

What is the output of the following code?

```python
for x in [3, 5, 8]:
    if x % 2 == 0:
        print("even", x)
        break
else:
    print("all odd")
```

- A. `even 8` **(correct)**
- B. `even 3`
- C. `all odd`
- D. `even 8 all odd`

**Solution:** The loop finds 8 as the first even number. It prints even 8 and runs `break`. The `else` block is skipped after a `break`.

### Question 10 (Block 2)

What is the output of the following code?

```python
for a in range(1, 4):
    for b in range(1, 4):
        if a * b == 4:
            print(a, b, end=" ")
```

- A. `4 1`
- B. `1 4 2 2`
- C. `2 2` **(correct)**
- D. `2 2 4 1`

**Solution:** Both loops stop at 3. The only pair with a product of 4 is 2 and 2.

### Question 11 (Block 2)

What is the output of the following code?

```python
t = 15
if t < 10:
    print("cold")
elif t < 20 and t != 15:
    print("mild")
elif t == 15 or t > 30:
    print("special")
else:
    print("hot")
```

- A. `special` **(correct)**
- B. `hot`
- C. `cold`
- D. `mild`

**Solution:** 15 is not below 10. The second test fails because `t != 15` is false. The third test, `t == 15`, is true, so special prints.

### Question 12 (Block 2)

Which of the following statements about `range()` are true? (Select two answers)

- A. `The stop value is never included.` **(correct)**
- B. ``range(5, 0)` counts down.`
- C. ``range(1, 4)` includes 4.`
- D. ``range(3)` starts at 0.` **(correct)**

**Solution:** `range(1, 4)` gives 1, 2 and 3. Without a negative step, `range(5, 0)` is empty.

### Question 13 (Block 2)

What is the output of the following code?

```python
c = 0
for i in range(1, 9):
    if i % 2:
        continue
    if i > 6:
        break
    c += i
print(c)
```

- A. `20`
- B. `6`
- C. `9`
- D. `12` **(correct)**

**Solution:** `continue` skips the odd numbers. The even values 2, 4 and 6 are added. At 8, the test `i > 6` is true, so `break` ends the loop. The sum is 12.

### Question 14 (Block 2)

What is the output of the following code?

```python
x = 1
while x < 100:
    x *= 3
print(x)
```

- A. `100`
- B. `729`
- C. `81`
- D. `243` **(correct)**

**Solution:** x goes 1, 3, 9, 27, 81, 243. At 81 the test `x < 100` is true, so one more multiply gives 243. Then the loop ends.

### Question 15 (Block 2)

What is the output of the following code?

```python
for i in range(3):
    for j in range(i + 1):
        print("#", end="")
    print()
```

- A. `## ## ##`
- B. `# ## ###` **(correct)**
- C. `### ## #`
- D. `# # #`

**Solution:** The inner loop runs i + 1 times, so the rows have one, two and three hash signs. The empty `print()` ends each row.

### Question 16 (Block 2)

What is the output of the following code?

```python
found = False
for n in [4, 7, 9]:
    if n > 6:
        found = True
        break
print(found, n)
```

- A. `True 4`
- B. `True 9`
- C. `False 9`
- D. `True 7` **(correct)**

**Solution:** The first n above 6 is 7. The loop sets found to True and breaks, so n stays 7.

### Question 17 (Block 3)

What is the output of the following code?

```python
nums = [4, 8, 15, 16, 23, 42]
print(nums[0], nums[-1], nums[2:4], len(nums))
```

- A. `4 42 [15, 16] 5`
- B. `4 42 [15, 16, 23] 6`
- C. `4 42 [15, 16] 6` **(correct)**
- D. `4 23 [15, 16] 6`

**Solution:** Index 0 is the first item and index -1 is the last. `nums[2:4]` takes indexes 2 and 3. The list has six items.

### Question 18 (Block 3)

What is the output of the following code?

```python
lst = [1, 2, 3]
lst2 = lst + [4]
lst.append(5)
print(lst, lst2)
```

- A. `[1, 2, 3, 5] [1, 2, 3, 5]`
- B. `[1, 2, 3, 4, 5] [1, 2, 3, 4]`
- C. `[1, 2, 3, 5] [1, 2, 3, 4]` **(correct)**
- D. `[1, 2, 3] [1, 2, 3, 4]`

**Solution:** The `+` operator makes a new list, so `lst2` is separate from `lst`. The later append changes only `lst`.

### Question 19 (Block 3)

What is the output of the following code?

```python
t = ("a", "b", "c")
a, b, c = t
print(c + b + a, t.index("b"), t.count("a"))
```

- A. `cba 1 1` **(correct)**
- B. `abc 1 1`
- C. `cba 2 1`
- D. `cba 1 0`

**Solution:** The tuple unpacks into a, b and c. Joining c + b + a gives cba. "b" is at index 1, and "a" appears once.

### Question 20 (Block 3)

What is the output of the following code?

```python
d = {"one": 1, "two": 2, "three": 3}
del d["two"]
d["four"] = 4
print(sorted(d), len(d))
```

- A. `['one', 'three'] 2`
- B. `['one', 'three', 'four'] 3`
- C. `['four', 'one', 'three'] 3` **(correct)**
- D. `['four', 'one', 'three'] 4`

**Solution:** `del` removes the key two, and then four is added. That leaves three keys. `sorted()` puts the keys in alphabetical order.

### Question 21 (Block 3)

What is the output of the following code?

```python
s = "Hello, PCEP!"
print(s[7:11], s[-1], s.find("P"), len(s))
```

- A. `PCEP ! 7 12` **(correct)**
- B. `PCEP P 7 12`
- C. `CEP ! 8 12`
- D. `PCEP ! 7 11`

**Solution:** P is at index 7, so `s[7:11]` is PCEP. Index -1 is the last character, !. The string has 12 characters, including the comma and space.

### Question 22 (Block 3)

Which of the following lines change the list `lst` in place? (Select two answers)

```python
lst = [3, 1, 2]
```

- A. `lst.sort()` **(correct)**
- B. `lst.append(1)` **(correct)**
- C. `lst + [1]`
- D. `sorted(lst)`

**Solution:** `append` and `sort` change the list itself. `sorted()` and `+` build a new list and leave `lst` as it was.

### Question 23 (Block 3)

What is the output of the following code?

```python
scores = {"ann": 90, "bob": 75, "cy": 82}
best = max(scores.values())
names = []
for n in scores:
    if scores[n] > 80:
        names.append(n)
print(best, names)
```

- A. `90 ['ann', 'bob', 'cy']`
- B. `90 ['ann', 'cy']` **(correct)**
- C. `75 ['ann', 'cy']`
- D. `90 ['ann']`

**Solution:** The highest value is 90. The loop keeps the names with a score above 80, which are ann and cy.

### Question 24 (Block 3)

What is the output of the following code?

```python
matrix = [[1, 2], [3, 4]]
print(matrix[1][0], len(matrix), matrix[0] + matrix[1])
```

- A. `3 2 [[1, 2], [3, 4]]`
- B. `3 4 [1, 2, 3, 4]`
- C. `3 2 [1, 2, 3, 4]` **(correct)**
- D. `2 2 [1, 2, 3, 4]`

**Solution:** `matrix[1][0]` is the first item of the second row, 3. The outer list has two rows. Adding two lists joins them.

### Question 25 (Block 3)

What is the output of the following code?

```python
text = "a,b;c"
text = text.replace(";", ",")
parts = text.split(",")
print(parts, len(parts), "".join(parts[::-1]))
```

- A. `['a,b', 'c'] 2 cba`
- B. `['a', 'b', 'c'] 5 cba`
- C. `['a', 'b', 'c'] 3 abc`
- D. `['a', 'b', 'c'] 3 cba` **(correct)**

**Solution:** `replace` turns the semicolon into a comma, and `split` gives three parts. `parts[::-1]` reverses them, and `join` makes cba.

### Question 26 (Block 4)

What is the output of the following code?

```python
def pw(base, exp=2):
    return base ** exp

print(pw(3), pw(2, 3), pw(exp=0, base=9))
```

- A. `6 8 1`
- B. `9 8 1` **(correct)**
- C. `9 6 1`
- D. `9 8 9`

**Solution:** The default exponent is 2, so `pw(3)` is 9. `pw(2, 3)` is 8. Keyword arguments can come in any order, so `pw(exp=0, base=9)` is 1.

### Question 27 (Block 4)

What is the output of the following code?

```python
def inc(lst):
    lst.append(len(lst))

nums = []
inc(nums)
inc(nums)
print(nums)
```

- A. `[0, 0]`
- B. `[1, 2]`
- C. `[0, 1]` **(correct)**
- D. `[]`

**Solution:** The function appends the current length of the list. The first call adds 0, and the second call adds 1.

### Question 28 (Block 4)

What is the output of the following code?

```python
def f(x):
    x * 2

print(f(4))
```

- A. `None` **(correct)**
- B. `TypeError`
- C. `4`
- D. `8`

**Solution:** The function computes `x * 2` but has no `return`. So it gives back None.

### Question 29 (Block 4)

What happens when the following code runs?

```python
def f():
    v = 3
    return v

f()
print(v)
```

- A. `None`
- B. `NameError` **(correct)**
- C. `3`
- D. `UnboundLocalError`

**Solution:** The variable `v` exists only inside the function. Outside it, the name is not defined, so Python raises NameError.

### Question 30 (Block 4)

What is the output of the following code?

```python
def parse(s):
    try:
        return int(s)
    except ValueError:
        return -1

print(parse("12"), parse("1x"), parse(""))
```

- A. `12 1 -1`
- B. `12 ValueError -1`
- C. `12 -1 -1` **(correct)**
- D. `12 -1 0`

**Solution:** `int("12")` works. `int("1x")` and `int("")` both raise ValueError, so the function returns -1 each time.

### Question 31 (Block 4)

What is the output of the following code?

```python
try:
    print("a")
    x = 1 / 0
    print("b")
except ZeroDivisionError:
    print("c")
finally:
    print("d")
```

- A. `a d`
- B. `a b c d`
- C. `a c d` **(correct)**
- D. `a c`

**Solution:** a prints first. Then 1 / 0 raises ZeroDivisionError, so b is skipped. The `except` block prints c, and `finally` prints d.

### Question 32 (Block 4)

Which of the following statements are true? (Select two answers)

- A. ``return` ends the function at once.` **(correct)**
- B. `A function can be called before it is defined.`
- C. `Parameters with defaults must come first.`
- D. `A function with no `return` gives back None.` **(correct)**

**Solution:** A call needs the function to be defined first. Parameters with defaults come after the required ones.

### Question 33 (Block 4)

What is the output of the following code?

```python
def c(n):
    if n <= 0:
        return 0
    return 1 + c(n - 2)

print(c(7))
```

- A. `7`
- B. `3`
- C. `4` **(correct)**
- D. `5`

**Solution:** The calls use 7, 5, 3 and 1, and each adds 1. The next value is -1, so it returns 0. The total is 4.

### Question 34 (Block 4)

What is the output of the following code?

```python
def div(a, b):
    if b == 0:
        raise ZeroDivisionError("no")
    return a / b

try:
    div(1, 0)
except ZeroDivisionError as e:
    print("err", e)
print(div(4, 2))
```

- A. `no 2.0`
- B. `err 2.0`
- C. `err no 2`
- D. `err no 2.0` **(correct)**

**Solution:** The first call raises ZeroDivisionError with the message no. The `except` block prints it. Then 4 / 2 gives the float 2.0.

### Question 35 (Block 4)

What is the output of the following code?

```python
def mm(a, b):
    return min(a, b), max(a, b)

lo, hi = mm(9, 4)
print(lo, hi, mm(b=1, a=2))
```

- A. `4 9 (1, 2)` **(correct)**
- B. `9 4 (1, 2)`
- C. `4 9 1 2`
- D. `4 9 (2, 1)`

**Solution:** The function returns the smaller value first and then the larger one. `mm(9, 4)` unpacks to 4 and 9. `mm(b=1, a=2)` returns the tuple (1, 2).
