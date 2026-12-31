"""
PCEP Practice Exams - question bank for Exam E and Exam F.
Hoodtronics LLC — Indianapolis, IN

This file is read by scripts/build_exams.py. Do not run it on its own.
Each exam has 35 questions: 6 in Block 1, 10 in Block 2, 9 in Block 3, 10 in Block 4.
The first option listed is the correct one. The build script shuffles the options.
"""
from build_exams import (Q, run, illegal_names, raises_in_option,
                         infinite_loops, valid_calls)
from more_exams import legal_names

OUT = "What is the output of the following code?"


def raises_any(q):
    """Indexes of options that raise any exception after q['code'] has run."""
    hits = set()
    for i, opt in enumerate(q["options"]):
        _, exc, _ = run(q["code"] + "\n" + opt)
        if exc is not None:
            hits.add(i)
    return hits


def true_exprs(q):
    """Indexes of option expressions that evaluate to True after q['code'] has run."""
    ns = {}
    exec(q["code"], ns)
    return {i for i, opt in enumerate(q["options"]) if eval(opt, ns)}


# ----------------------------------------------------------------- EXAM E
EXAM_E = [
    # ---- Block 1 (6)
    Q(1, OUT, ["1+2=3", "1 + 2 = 3", "1+2 3", "12=3"], 0,
      "The first print joins 1 and 2 with a plus sign. Its `end` adds an equals sign, so no newline follows. "
      "The second print adds 3 on the same line.",
      code='print("1", "2", sep="+", end="=")\nprint(1 + 2)', expect="out"),
    Q(1, "What is the output if the user enters two lines containing `6` and `2` respectively?",
      ["3 66", "3 12", "3.0 66", "3 62"], 0,
      "`int()` turns the text into numbers, so 6 // 2 is 3. "
      "Repeating the text \"6\" twice gives 66.",
      code="a = input()\nb = input()\nprint(int(a) // int(b), a * 2)", stdin=["6", "2"], expect="out"),
    Q(1, "Which of the following variable names are legal? (Select two answers)",
      ["_total", "price2", "class", "2price"], [0, 1],
      "`class` is a reserved word. A name cannot start with a digit. "
      "`_total` and `price2` follow the naming rules.",
      multi=True, check=legal_names),
    Q(1, OUT, ["14 20 256", "20 20 64", "14 20 64", "14 25 256"], 0,
      "Multiplication comes before addition, so 2 + 3 * 4 is 14. Brackets make (2 + 3) * 4 equal to 20. "
      "The `**` operator groups from the right, so 2 ** 2 ** 3 is 2 ** 8, which is 256.",
      code="print(2 + 3 * 4, (2 + 3) * 4, 2 ** 2 ** 3)", expect="out"),
    Q(1, OUT, ["3", "4", "5", "3.75"], 0,
      "x goes 7, then 5, then 15. The last step, `//=`, gives 15 // 4, which is 3. "
      "Floor division of integers stays an integer.",
      code="x = 7\nx -= 2\nx *= 3\nx //= 4\nprint(x)", expect="out"),
    Q(1, OUT, ["False False True True", "False True True True", "False False False True", "True False True True"], 0,
      "The number 0 and the empty string are false. Any non-empty string is true, including \"False\". "
      "Any non-zero number is true.",
      code='print(bool(0), bool(""), bool("False"), bool(-1))', expect="out"),
    # ---- Block 2 (10)
    Q(2, OUT, ["5 3 1", "5 3 1 -1", "5 4 3 2 1", "4 2 0"], 0,
      "The step of -2 counts down from 5. The values are 5, 3 and 1. The stop value 0 is never included.",
      code='for i in range(5, 0, -2):\n    print(i, end=" ")', expect="out"),
    Q(2, OUT, ["end 6", "end 5", "6", "end 4"], 0,
      "i goes 2, 4, then 6. The loop ends without a `break`, so the `else` block runs. It shows the final i, 6.",
      code='i = 0\nwhile i < 5:\n    i += 2\nelse:\n    print("end", i)', expect="out"),
    Q(2, OUT, ["6", "none 6", "none 2", "none"], 0,
      "When n reaches 6, `6 % 3` is 0, so the `break` runs. The `else` of a loop is skipped after a `break`. "
      "The variable n keeps the value 6.",
      code='for n in [2, 4, 6]:\n    if n % 3 == 0:\n        break\nelse:\n    print("none")\nprint(n)',
      expect="out"),
    Q(2, OUT, ["4", "6", "3", "9"], 0,
      "The inner loop adds 0 for i = 1. It adds 0 and 1 for i = 2. It adds 0, 1 and 2 for i = 3. "
      "The total is 0 + 1 + 3, which is 4.",
      code="c = 0\nfor i in range(1, 4):\n    for j in range(i):\n        c += j\nprint(c)", expect="out"),
    Q(2, OUT, ["B", "A", "C", "A B"], 0,
      "12 is greater than 10, but `12 % 2` is 0, so the first test is false. "
      "The `elif` test, `v > 10`, is true, so B prints.",
      code='v = 12\nif v > 10 and v % 2:\n    print("A")\nelif v > 10:\n    print("B")\nelse:\n    print("C")',
      expect="out"),
    Q(2, "Which of the following code snippets run forever? (Select two answers)",
      ["while True:\n    pass", "n = 5\nwhile n > 0:\n    n += 1",
       "n = 0\nwhile n < 3:\n    n += 1", "while True:\n    break"], [0, 1],
      "`while True` with no `break` never ends. The second loop makes n larger, so `n > 0` stays true. "
      "The other two loops end.",
      multi=True, check=infinite_loops),
    Q(2, OUT, ["1 3", "1 3 5", "1 3 4", "2 4"], 0,
      "`continue` skips the even values. When i reaches 5, the test `i > 4` is true, so `break` ends the loop. "
      "Only 1 and 3 print.",
      code='for i in range(6):\n    if i % 2 == 0:\n        continue\n    if i > 4:\n        break\n    print(i, end=" ")',
      expect="out"),
    Q(2, OUT, ["8", "9", "5", "11"], 0,
      "range(2, 9, 3) gives 2, 5 and 8. The loop variable keeps its last value after the loop, which is 8.",
      code="for i in range(2, 9, 3):\n    pass\nprint(i)", expect="out"),
    Q(2, OUT, ["6", "5", "7", "4"], 0,
      "n goes 10, 5, 16, 8, 4, 2, 1. That takes six steps, so steps ends at 6.",
      code="n = 10\nsteps = 0\nwhile n != 1:\n    if n % 2 == 0:\n        n //= 2\n    else:\n        n = 3 * n + 1\n    steps += 1\nprint(steps)",
      expect="out"),
    Q(2, OUT, ["0 0 0 1 1 0", "0 0 0 1 1 0 2 0", "0 0 0 1", "0 0 1 0 2 0"], 0,
      "`break` stops only the inner loop. It runs as soon as i + j equals 2. "
      "So the pairs 0 0, 0 1 and 1 0 print.",
      code='for i in range(3):\n    for j in range(3):\n        if i + j == 2:\n            break\n        print(i, j, end=" ")',
      expect="out"),
    # ---- Block 3 (9)
    Q(3, OUT, ["[1, 2, 3, 4] 4", "[1, 2, 3] 4", "[1, 2, 3] 3", "[1, 2, 3, 4] 3"], 0,
      "`b = a` does not copy the list. Both names point to the same list. "
      "So the append shows up in `a`, and `b` has four items.",
      code="a = [1, 2, 3]\nb = a\nb.append(4)\nprint(a, len(b))", expect="out"),
    Q(3, OUT, ["(2, 3) 3 3", "[2, 3] 3 3", "(2, 3) 2 3", "(1, 2) 3 3"], 0,
      "A slice of a tuple is a tuple. `t[1:]` is (2, 3). Index -1 is the last item, 3. The tuple has three items.",
      code="t = (1, 2, 3)\nprint(t[1:], t[-1], len(t))", expect="out"),
    Q(3, OUT, ["3 10 ['a', 'b', 'c']", "3 1 ['a', 'b', 'c']", "2 10 ['a', 'b']", "3 10 [1, 2, 3]"], 0,
      "Assigning to a new key adds it, so d has three keys. Assigning to an existing key replaces the value. "
      "`list(d)` gives the keys in insertion order.",
      code='d = {"a": 1, "b": 2}\nd["c"] = 3\nd["a"] = 10\nprint(len(d), d["a"], list(d))', expect="out"),
    Q(3, OUT, ["yth n PY", "yt n PY", "yth P PY", "yth n py"], 0,
      "`s[1:4]` takes the characters at index 1, 2 and 3, which are yth. "
      "`s[::-1]` reverses the string, and its first character is n. `s.upper()[:2]` is PY.",
      code='s = "Python"\nprint(s[1:4], s[::-1][0], s.upper()[:2])', expect="out"),
    Q(3, "Which of the following lines raise an error? (Select two answers)",
      ["t[0] = 5", "t.append(3)", "t + (3,)", "t * 2"], [0, 1],
      "A tuple cannot be changed after it is created. Item assignment raises TypeError, and `append` does not exist for tuples. "
      "Joining or repeating a tuple makes a new one.",
      code="t = (1, 2)", multi=True, check=raises_any),
    Q(3, OUT, ["[1, 9, 3, 5, 8]", "[1, 3, 9, 5, 8]", "[9, 1, 3, 5, 8]", "[1, 9, 3, 5]"], 0,
      "`sort()` orders the list as [1, 3, 5, 8]. Then `insert(1, 9)` puts 9 at index 1 and moves the rest along.",
      code="lst = [5, 3, 8, 1]\nlst.sort()\nlst.insert(1, 9)\nprint(lst)", expect="out"),
    Q(3, OUT, ["None 0 True", "KeyError", "0 0 True", "None 0 False"], 0,
      "`get` returns None for a missing key unless you give a default. "
      "It never raises KeyError. The test `\"x\" in d` checks the keys, so it is True.",
      code='d = {"x": 1}\nprint(d.get("y"), d.get("y", 0), "x" in d)', expect="out"),
    Q(3, OUT, ["3 a+b+c", "5 a+b+c", "3 a-b-c", "3 abc"], 0,
      "`split(\"-\")` gives three pieces. `\"+\".join(words)` joins them with plus signs.",
      code='words = "a-b-c".split("-")\nprint(len(words), "+".join(words))', expect="out"),
    Q(3, OUT, ["[1, 2, 3] [9, 2, 3]", "[9, 2, 3] [9, 2, 3]", "[1, 2, 3] [1, 2, 3]", "[9, 2, 3] [1, 2, 3]"], 0,
      "The slice `x[:]` makes a real copy. Changing the copy does not change the original.",
      code="x = [1, 2, 3]\ny = x[:]\ny[0] = 9\nprint(x, y)", expect="out"),
    # ---- Block 4 (10)
    Q(4, OUT, ["6 13", "6 6", "6 14", "12 13"], 0,
      "`f(1)` uses both defaults, so the sum is 1 + 2 + 3, which is 6. "
      "`f(1, c=10)` keeps b as 2, so the sum is 1 + 2 + 10, which is 13.",
      code="def f(a, b=2, c=3):\n    return a + b + c\n\nprint(f(1), f(1, c=10))", expect="out"),
    Q(4, OUT, ["10 4", "10 5", "8 4", "8 5"], 0,
      "The function changes its own copy of x, not the variable n. It returns (4 + 1) * 2, which is 10. "
      "The outer n stays 4.",
      code="def g(x):\n    x = x + 1\n    return x * 2\n\nn = 4\nprint(g(n), n)", expect="out"),
    Q(4, OUT, ["h None", "h", "None", "h h"], 0,
      "Calling `h()` prints h. The function has no `return`, so `v` is None. The second print shows None.",
      code='def h():\n    print("h")\n\nv = h()\nprint(v)', expect="out"),
    Q(4, OUT, ["10 5", "10 10", "5 5", "5 10"], 0,
      "The `x` inside the function is a new local variable. It does not change the outer x, which stays 5.",
      code="x = 5\n\ndef f():\n    x = 10\n    return x\n\nprint(f(), x)", expect="out"),
    Q(4, OUT, ["O F", "E F", "O", "E O F"], 0,
      "`int(\"7\")` works, so there is no exception. The `else` block runs and prints O. "
      "The `finally` block always runs and prints F.",
      code='try:\n    n = int("7")\nexcept ValueError:\n    print("E", end=" ")\nelse:\n    print("O", end=" ")\nfinally:\n    print("F")',
      expect="out"),
    Q(4, OUT, ["K", "I", "I K", "The program crashes"], 0,
      "A missing dictionary key raises KeyError. The `IndexError` branch does not match, so the `KeyError` branch runs.",
      code='d = {}\ntry:\n    print(d["k"])\nexcept IndexError:\n    print("I")\nexcept KeyError:\n    print("K")',
      expect="out"),
    Q(4, "Which of the following calls are valid? (Select two answers)",
      ["f(1, 2)", "f(y=1, x=2)", "f(1)", "f(1, 2, 3, 4)"], [0, 1],
      "`x` and `y` are required, and z is optional. Keyword arguments can come in any order. "
      "`f(1)` is missing y, and `f(1, 2, 3, 4)` has too many arguments.",
      code="def f(x, y, z=0):\n    return x + y + z", multi=True, check=valid_calls),
    Q(4, OUT, ["10", "4", "24", "6"], 0,
      "The function adds n to the result for n - 1. For 4 that is 4 + 3 + 2 + 1 + 0, which is 10.",
      code="def r(n):\n    if n == 0:\n        return 0\n    return n + r(n - 1)\n\nprint(r(4))", expect="out"),
    Q(4, OUT, ["caught neg", "neg", "caught", "ValueError: neg"], 0,
      "`raise` creates a ValueError with the message neg. The `except` block catches it and prints the message with `e`.",
      code='def chk(v):\n    if v < 0:\n        raise ValueError("neg")\n    return v\n\ntry:\n    chk(-1)\nexcept ValueError as e:\n    print("caught", e)',
      expect="out"),
    Q(4, OUT, ["[1, 0] [9]", "[1] [9]", "[9] [9]", "[1, 0] [1, 0]"], 0,
      "`append` changes the list that the caller passed in. The line `items = [9]` then points the local name at a new list. "
      "The function returns that new list.",
      code="def add(items):\n    items.append(0)\n    items = [9]\n    return items\n\ndata = [1]\nr = add(data)\nprint(data, r)",
      expect="out"),
]

# ----------------------------------------------------------------- EXAM F
EXAM_F = [
    # ---- Block 1 (6)
    Q(1, OUT, ["abb|---", "abab|---", "abb|-3", "ab2|---"], 0,
      "Repetition comes before joining, so \"b\" * 2 is bb and the first item is abb. "
      "The second item is three hyphens. The separator is a vertical bar.",
      code='print("a" + "b" * 2, "-" * 3, sep="|")', expect="out"),
    Q(1, "What is the output if the user enters `12`?",
      ["12! 3.0", "12! 3", "3.0 12!", "12! 3.00"], 0,
      "`input()` gives the text 12, and adding \"!\" joins them. `int(n) / 4` is true division, so it gives the float 3.0.",
      code='n = input()\nprint(n + "!", int(n) / 4)', stdin=["12"], expect="out"),
    Q(1, "Which of the following variable names are illegal? (Select two answers)",
      ["my-name", "for", "_x1", "Total"], [0, 1],
      "A hyphen is not allowed in a name, and `for` is a reserved word. `_x1` and `Total` are legal.",
      multi=True, check=lambda q: illegal_names(q["options"])),
    Q(1, OUT, ["3 2 -4 3.4", "3 2 -3 3.4", "3 2 -4 3", "3 3 -4 3.4"], 0,
      "`//` rounds down, so 17 // 5 is 3 and -17 // 5 is -4. The remainder is 2. `/` keeps the fraction, giving 3.4.",
      code="print(17 // 5, 17 % 5, -17 // 5, 17 / 5)", expect="out"),
    Q(1, OUT, ["True True True", "True ZeroDivisionError True", "False True True", "True True False"], 0,
      "`1 > 2` is false, so the `and` is false and `not` makes it True. "
      "The `or` stops at the true left side, so the division never runs. Also 2 == 2.0 is True.",
      code="print(not (3 > 2 and 1 > 2), 3 > 2 or 1 / 0 > 0, 2 == 2.0)", expect="out"),
    Q(1, OUT, ["10 55 False", "10 10 True", "55 55 False", "10 55 True"], 0,
      "`int(x) * 2` is the number 10. `x * 2` repeats the text, giving 55. "
      "An integer and a string have different types, so the comparison is False.",
      code='x = "5"\ny = int(x) * 2\nz = x * 2\nprint(y, z, type(y) == type(z))', expect="out"),
    # ---- Block 2 (10)
    Q(2, OUT, ["1 5 9", "1 5", "1 5 9 13", "1 4 7"], 0,
      "range(1, 10, 4) gives 1, 5 and 9. The next value, 13, is past the stop of 10.",
      code='for i in range(1, 10, 4):\n    print(i, end=" ")', expect="out"),
    Q(2, OUT, ["3 2 1", "3 2 1 0", "2 1 0", "3 2"], 0,
      "The value 0 is false, so the loop stops before printing it. n prints as 3, 2 and 1.",
      code='n = 3\nwhile n:\n    print(n, end=" ")\n    n -= 1', expect="out"),
    Q(2, OUT, ["0 1 2 end", "0 1 2", "end", "0 1 end"], 0,
      "There is no `break`, so the loop ends normally. Then the `else` block runs and prints end.",
      code='for i in range(3):\n    print(i, end=" ")\nelse:\n    print("end")', expect="out"),
    Q(2, OUT, ["6", "4", "10", "16"], 0,
      "The count rises only when i is less than j. The pairs are (0,1), (0,2), (0,3), (1,2), (1,3) and (2,3). That is 6.",
      code="c = 0\nfor i in range(4):\n    for j in range(4):\n        if i < j:\n            c += 1\nprint(c)",
      expect="out"),
    Q(2, OUT, ["N", "T N", "Y", "T Y"], 0,
      "The first `if` is false because 0 is false. The second `if not x` is true, so N prints. "
      "Its `else` branch is skipped.",
      code='x = 0\nif x:\n    print("T")\nif not x:\n    print("N")\nelse:\n    print("Y")', expect="out"),
    Q(2, "Which of the following statements are true? (Select two answers)",
      ["`break` ends the innermost loop at once.", "`continue` skips the rest of the current pass.",
       "`pass` ends the loop.", "A loop `else` runs after a `break`."], [0, 1],
      "`pass` does nothing at all. A loop `else` is skipped when a `break` runs.",
      multi=True, prose=True),
    Q(2, OUT, ["19", "28", "9", "16"], 0,
      "`continue` skips 3 and 6. The loop adds 1, 2, 4, 5 and 7, which makes 19.",
      code="total = 0\nfor i in range(1, 8):\n    if i % 3 == 0:\n        continue\n    total += i\nprint(total)",
      expect="out"),
    Q(2, OUT, ["4", "3", "5", "0"], 0,
      "i goes 1, 2, 3 and then 4. At 4, the test `i % 4 == 0` is true, so the loop breaks. Then 4 prints.",
      code="i = 0\nwhile True:\n    i += 1\n    if i % 4 == 0:\n        break\nprint(i)", expect="out"),
    Q(2, OUT, ["001012", "012012012", "000111222", "0 1 2"], 0,
      "`continue` skips any j that is larger than i. i = 0 prints 0. i = 1 prints 01. i = 2 prints 012. "
      "Joined together, that is 001012.",
      code='for i in range(3):\n    for j in range(3):\n        if j > i:\n            continue\n        print(j, end="")',
      expect="out"),
    Q(2, OUT, ["120 1", "120 0", "24 1", "120 5"], 0,
      "The loop multiplies r by 5, 4, 3 and 2. That gives 120. The loop stops when n is 1.",
      code="n = 5\nr = 1\nwhile n > 1:\n    r *= n\n    n -= 1\nprint(r, n)", expect="out"),
    # ---- Block 3 (9)
    Q(3, OUT, ["[3, 1, 2] [1, 2, 3]", "[1, 2, 3] [1, 2, 3]", "[3, 1, 2] [3, 1, 2]", "[1, 2, 3] [3, 1, 2]"], 0,
      "`sorted()` returns a new sorted list and leaves the original alone.",
      code="a = [3, 1, 2]\nb = sorted(a)\nprint(a, b)", expect="out"),
    Q(3, OUT, ["[2, 3, 4] [1, 3, 5] [4, 5]", "[2, 3, 4] [1, 3, 5] [5]",
               "[1, 2, 3] [1, 3, 5] [4, 5]", "[2, 3, 4, 5] [1, 3, 5] [4, 5]"], 0,
      "`lst[1:4]` takes indexes 1 to 3. `lst[::2]` takes every second item. `lst[-2:]` takes the last two.",
      code="lst = [1, 2, 3, 4, 5]\nprint(lst[1:4], lst[::2], lst[-2:])", expect="out"),
    Q(3, OUT, ["{'a': 5, 'b': 2}", "{'a': 1, 'b': 2}", "{'a': 5}", "{'b': 2, 'a': 5}"], 0,
      "`update` adds new keys and replaces the value of existing keys. Key a becomes 5, and key b is added at the end.",
      code='d = {"a": 1}\nd.update({"b": 2, "a": 5})\nprint(d)', expect="out"),
    Q(3, OUT, ["<class 'tuple'> <class 'int'>", "<class 'tuple'> <class 'tuple'>",
               "<class 'int'> <class 'int'>", "<class 'int'> <class 'tuple'>"], 0,
      "A one-item tuple needs a trailing comma, as in `(5,)`. Without the comma, `(5)` is just the number 5 in brackets.",
      code="t = (5,)\nu = (5)\nprint(type(t), type(u))", expect="out"),
    Q(3, OUT, ["heLLo, worLd", "HeLLo, WorLd", "hello, world", "heLLo,worLd"], 0,
      "`strip()` removes the outer spaces. `lower()` makes every letter small. Then `replace` turns each l into L.",
      code='s = "  Hello, World  "\nprint(s.strip().lower().replace("l", "L"))', expect="out"),
    Q(3, "Which of the following expressions are True? (Select two answers)",
      ["y is x", "z is x", "z == x", "y is z"], [0, 2],
      "`y = x` gives a second name for the same list, so `y is x` is True. "
      "`x[:]` is a separate list with equal contents, so `z == x` is True but `z is x` is False.",
      code="x = [1, 2, 3]\ny = x\nz = x[:]", multi=True, check=true_exprs),
    Q(3, OUT, ["6 True False", "6 True True", "3 True False", "6 False False"], 0,
      "Looping over a dictionary gives its keys, so the loop adds the values 1, 2 and 3. "
      "The `in` test checks keys only. \"b\" is a key, but 2 is a value.",
      code='d = {"a": 1, "b": 2, "c": 3}\ntotal = 0\nfor k in d:\n    total += d[k]\nprint(total, "b" in d, 2 in d)',
      expect="out"),
    Q(3, OUT, ["['c', 'a', 'b'] d", "['d', 'c', 'a', 'b'] d", "['c', 'a', 'b'] c", "['a', 'b', 'd'] d"], 0,
      "After the append and reverse, the list is ['d', 'c', 'a', 'b']. `pop(0)` removes and returns the first item, d.",
      code='words = ["b", "a", "c"]\nwords.append("d")\nwords.reverse()\nr = words.pop(0)\nprint(words, r)',
      expect="out"),
    Q(3, OUT, ["2 2 1", "3 2 1", "2 3 1", "2 2 0"], 0,
      "The text \"an\" appears twice in banana. `find(\"n\")` gives the first n at index 2. The first a is at index 1.",
      code='s = "banana"\nprint(s.count("an"), s.find("n"), s.index("a"))', expect="out"),
    # ---- Block 4 (10)
    Q(4, OUT, ["6 10 16", "6 10 8", "6 7 16", "12 10 16"], 0,
      "The default h is 2, so `area(3)` is 6. Keyword arguments can come in any order, so `area(h=5, w=2)` is 10. "
      "`area(4, 4)` is 16.",
      code="def area(w, h=2):\n    return w * h\n\nprint(area(3), area(h=5, w=2), area(4, 4))", expect="out"),
    Q(4, OUT, ["3", "1", "2", "4"], 0,
      "Each call returns the number plus 1, and the result is stored back in a. So a goes from 1 to 2 and then 3.",
      code="def f(n):\n    n += 1\n    return n\n\na = 1\na = f(a)\na = f(a)\nprint(a)", expect="out"),
    Q(4, OUT, ["None", "pos", "False", "0"], 0,
      "The `if` test is false for -1, so the function reaches its end with no `return`. Such a function returns None.",
      code='def show(x):\n    if x > 0:\n        return "pos"\n\nprint(show(-1))', expect="out"),
    Q(4, OUT, ["7", "0", "5", "UnboundLocalError"], 0,
      "`global total` lets the function change the outer variable. The two calls add 2 and 5.",
      code="total = 0\n\ndef add(n):\n    global total\n    total += n\n\nadd(2)\nadd(5)\nprint(total)", expect="out"),
    Q(4, OUT, ["fin try", "try fin", "try", "fin"], 0,
      "The `finally` block runs before the function hands back its value. So fin prints first, and then the print shows try.",
      code='def f():\n    try:\n        return "try"\n    finally:\n        print("fin")\n\nprint(f())', expect="out"),
    Q(4, OUT, ["4 V V", "4 V", "4 x V", "V V V"], 0,
      "`int(\"4\")` works. `int(\"x\")` and `int(\"\")` both raise ValueError, so each prints V.",
      code='for v in ["4", "x", ""]:\n    try:\n        print(int(v), end=" ")\n    except ValueError:\n        print("V", end=" ")',
      expect="out"),
    Q(4, "Which of the following lines raise ZeroDivisionError? (Select two answers)",
      ["print(1 / 0)", "print(7 % 0)", "print(0 / 7)", "print(7 % 3)"], [0, 1],
      "Dividing by zero raises the error, and so does taking a remainder with zero. "
      "Dividing zero by 7 is fine.",
      multi=True, check=raises_in_option("ZeroDivisionError")),
    Q(4, OUT, ["32", "10", "25", "64"], 0,
      "The function multiplies b by itself e times. So `pw(2, 5)` is 2 * 2 * 2 * 2 * 2, which is 32.",
      code="def pw(b, e):\n    if e == 0:\n        return 1\n    return b * pw(b, e - 1)\n\nprint(pw(2, 5))", expect="out"),
    Q(4, OUT, ["3 zero", "3.5 zero", "3 ZeroDivisionError", "zero zero"], 0,
      "`7 // 2` is 3, so the `else` block returns it. `1 // 0` raises ZeroDivisionError, and the `except` block returns zero.",
      code='def div(a, b):\n    try:\n        r = a // b\n    except ZeroDivisionError:\n        return "zero"\n    else:\n        return r\n\nprint(div(7, 2), div(1, 0))',
      expect="out"),
    Q(4, OUT, ["2 1 (4, 3)", "1 2 (3, 4)", "2 1 [4, 3]", "2 1 4 3"], 0,
      "A function can return several values as a tuple. `x, y = sw(1, 2)` unpacks it, so x is 2 and y is 1. "
      "Printing `sw(3, 4)` shows the tuple.",
      code="def sw(a, b):\n    return b, a\n\nx, y = sw(1, 2)\nprint(x, y, sw(3, 4))", expect="out"),
]
