"""
PCEP Practice Exams - question bank for Exam G and Exam H.
Hoodtronics LLC — Indianapolis, IN

This file is read by scripts/build_exams.py. Do not run it on its own.
Each exam has 35 questions: 6 in Block 1, 10 in Block 2, 9 in Block 3, 10 in Block 4.
The first option listed is the correct one. The build script shuffles the options.
"""
from build_exams import Q, run, illegal_names, valid_calls
from more_exams import legal_names
from exams_e_f import raises_any

OUT = "What is the output of the following code?"


def changes_list(q):
    """Indexes of options that change the list `lst` in place."""
    hits = set()
    for i, opt in enumerate(q["options"]):
        ns = {"lst": [3, 1, 2]}
        before = list(ns["lst"])
        exec(opt, ns)
        if ns["lst"] != before:
            hits.add(i)
    return hits


# ----------------------------------------------------------------- EXAM G
EXAM_G = [
    # ---- Block 1 (6)
    Q(1, OUT, ["xyz a-b", "x y z a-b", "xyz a- b", "xyz a-b-"], 0,
      "An empty `sep` joins x, y and z with no gaps. The second print ends with a hyphen, not a newline. "
      "The third print then continues on the same line.",
      code='print("x", "y", "z", sep="")\nprint("a", end="-")\nprint("b")', expect="out"),
    Q(1, "What is the output if the user enters `8`?",
      ["16 64 4.0", "88 64 4.0", "16 64 4", "16 16 4.0"], 0,
      "`int()` turns the text into the number 8. Then 8 * 2 is 16, and 8 ** 2 is 64. "
      "The `/` operator always gives a float, so 8 / 2 is 4.0.",
      code="n = int(input())\nprint(n * 2, n ** 2, n / 2)", stdin=["8"], expect="out"),
    Q(1, "Which of the following variable names are legal? (Select two answers)",
      ["total_cost", "_1", "while", "3d"], [0, 1],
      "`while` is a reserved word. A name cannot start with a digit. "
      "`total_cost` and `_1` follow the naming rules.",
      multi=True, check=legal_names),
    Q(1, OUT, ["4 5 2", "1 5 2", "4 5 6", "4 2 2"], 0,
      "`%` and `*` have the same priority and run from left to right. So `5 % 3 * 2` is 2 * 2, which is 4. "
      "Brackets change the order in the second one: 5 % 6 is 5. The last is 6 % 4, which is 2.",
      code="print(5 % 3 * 2, 5 % (3 * 2), 2 * 3 % 4)", expect="out"),
    Q(1, OUT, ["True True", "True False", "False True", "False False"], 0,
      "7 // 2 is 3, so the first test is 3 * 2 + 1 == 7, which is True. "
      "7 / 2 is 3.5, and 3.5 * 2 is 7.0, which equals 7.",
      code="print(7 // 2 * 2 + 7 % 2 == 7, 7 / 2 * 2 == 7)", expect="out"),
    Q(1, OUT, ["34 7 7.0 3333", "7 7 7.0 3333", "34 7 7 3333", "34 7 7.0 12"], 0,
      "Adding strings joins them, giving 34. Adding the converted numbers gives 7 and 7.0. "
      "A string times an integer repeats the string, so \"3\" four times is 3333.",
      code='s = "3"\nt = "4"\nprint(s + t, int(s) + int(t), float(s) + float(t), s * int(t))', expect="out"),
    # ---- Block 2 (10)
    Q(2, OUT, ["0 1 4", "1 4 9", "0 1 2", "0 2 4"], 0,
      "i takes the values 0, 1 and 2. The squares are 0, 1 and 4.",
      code='for i in range(3):\n    print(i * i, end=" ")', expect="out"),
    Q(2, OUT, ["2", "8", "5", "-4"], 0,
      "n goes 20, 14, 8, then 2. At 8 the test `n > 5` is still true. At 2 it is false, so the loop ends and 2 prints.",
      code="n = 20\nwhile n > 5:\n    n -= 6\nprint(n)", expect="out"),
    Q(2, OUT, ["even 8", "all odd", "even 8 all odd", "even 3"], 0,
      "The loop finds 8 as the first even number. It prints even 8 and runs `break`. The `else` block is skipped after a `break`.",
      code='for x in [3, 5, 8]:\n    if x % 2 == 0:\n        print("even", x)\n        break\nelse:\n    print("all odd")',
      expect="out"),
    Q(2, OUT, ["2 2", "2 2 4 1", "1 4 2 2", "4 1"], 0,
      "Both loops stop at 3. The only pair with a product of 4 is 2 and 2.",
      code='for a in range(1, 4):\n    for b in range(1, 4):\n        if a * b == 4:\n            print(a, b, end=" ")',
      expect="out"),
    Q(2, OUT, ["special", "mild", "hot", "cold"], 0,
      "15 is not below 10. The second test fails because `t != 15` is false. "
      "The third test, `t == 15`, is true, so special prints.",
      code='t = 15\nif t < 10:\n    print("cold")\nelif t < 20 and t != 15:\n    print("mild")\nelif t == 15 or t > 30:\n    print("special")\nelse:\n    print("hot")',
      expect="out"),
    Q(2, "Which of the following statements about `range()` are true? (Select two answers)",
      ["`range(3)` starts at 0.", "`range(1, 4)` includes 4.", "The stop value is never included.",
       "`range(5, 0)` counts down."], [0, 2],
      "`range(1, 4)` gives 1, 2 and 3. Without a negative step, `range(5, 0)` is empty.",
      multi=True, prose=True),
    Q(2, OUT, ["12", "20", "9", "6"], 0,
      "`continue` skips the odd numbers. The even values 2, 4 and 6 are added. At 8, the test `i > 6` is true, so `break` ends the loop. "
      "The sum is 12.",
      code="c = 0\nfor i in range(1, 9):\n    if i % 2:\n        continue\n    if i > 6:\n        break\n    c += i\nprint(c)",
      expect="out"),
    Q(2, OUT, ["243", "81", "100", "729"], 0,
      "x goes 1, 3, 9, 27, 81, 243. At 81 the test `x < 100` is true, so one more multiply gives 243. "
      "Then the loop ends.",
      code="x = 1\nwhile x < 100:\n    x *= 3\nprint(x)", expect="out"),
    Q(2, OUT, ["# ## ###", "### ## #", "# # #", "## ## ##"], 0,
      "The inner loop runs i + 1 times, so the rows have one, two and three hash signs. "
      "The empty `print()` ends each row.",
      code='for i in range(3):\n    for j in range(i + 1):\n        print("#", end="")\n    print()',
      expect="out"),
    Q(2, OUT, ["True 7", "True 9", "False 9", "True 4"], 0,
      "The first n above 6 is 7. The loop sets found to True and breaks, so n stays 7.",
      code="found = False\nfor n in [4, 7, 9]:\n    if n > 6:\n        found = True\n        break\nprint(found, n)",
      expect="out"),
    # ---- Block 3 (9)
    Q(3, OUT, ["4 42 [15, 16] 6", "4 23 [15, 16] 6", "4 42 [15, 16, 23] 6", "4 42 [15, 16] 5"], 0,
      "Index 0 is the first item and index -1 is the last. `nums[2:4]` takes indexes 2 and 3. The list has six items.",
      code="nums = [4, 8, 15, 16, 23, 42]\nprint(nums[0], nums[-1], nums[2:4], len(nums))", expect="out"),
    Q(3, OUT, ["[1, 2, 3, 5] [1, 2, 3, 4]", "[1, 2, 3, 5] [1, 2, 3, 5]", "[1, 2, 3] [1, 2, 3, 4]",
               "[1, 2, 3, 4, 5] [1, 2, 3, 4]"], 0,
      "The `+` operator makes a new list, so `lst2` is separate from `lst`. "
      "The later append changes only `lst`.",
      code="lst = [1, 2, 3]\nlst2 = lst + [4]\nlst.append(5)\nprint(lst, lst2)", expect="out"),
    Q(3, OUT, ["cba 1 1", "abc 1 1", "cba 2 1", "cba 1 0"], 0,
      "The tuple unpacks into a, b and c. Joining c + b + a gives cba. "
      "\"b\" is at index 1, and \"a\" appears once.",
      code='t = ("a", "b", "c")\na, b, c = t\nprint(c + b + a, t.index("b"), t.count("a"))', expect="out"),
    Q(3, OUT, ["['four', 'one', 'three'] 3", "['one', 'three', 'four'] 3", "['four', 'one', 'three'] 4",
               "['one', 'three'] 2"], 0,
      "`del` removes the key two, and then four is added. That leaves three keys. `sorted()` puts the keys in alphabetical order.",
      code='d = {"one": 1, "two": 2, "three": 3}\ndel d["two"]\nd["four"] = 4\nprint(sorted(d), len(d))',
      expect="out"),
    Q(3, OUT, ["PCEP ! 7 12", "PCEP ! 7 11", "CEP ! 8 12", "PCEP P 7 12"], 0,
      "P is at index 7, so `s[7:11]` is PCEP. Index -1 is the last character, !. The string has 12 characters, including the comma and space.",
      code='s = "Hello, PCEP!"\nprint(s[7:11], s[-1], s.find("P"), len(s))', expect="out"),
    Q(3, "Which of the following lines change the list `lst` in place? (Select two answers)",
      ["lst.append(1)", "lst.sort()", "sorted(lst)", "lst + [1]"], [0, 1],
      "`append` and `sort` change the list itself. `sorted()` and `+` build a new list and leave `lst` as it was.",
      code="lst = [3, 1, 2]", multi=True, check=changes_list),
    Q(3, OUT, ["90 ['ann', 'cy']", "90 ['ann']", "75 ['ann', 'cy']", "90 ['ann', 'bob', 'cy']"], 0,
      "The highest value is 90. The loop keeps the names with a score above 80, which are ann and cy.",
      code='scores = {"ann": 90, "bob": 75, "cy": 82}\nbest = max(scores.values())\nnames = []\nfor n in scores:\n    if scores[n] > 80:\n        names.append(n)\nprint(best, names)',
      expect="out"),
    Q(3, OUT, ["3 2 [1, 2, 3, 4]", "2 2 [1, 2, 3, 4]", "3 4 [1, 2, 3, 4]", "3 2 [[1, 2], [3, 4]]"], 0,
      "`matrix[1][0]` is the first item of the second row, 3. The outer list has two rows. Adding two lists joins them.",
      code="matrix = [[1, 2], [3, 4]]\nprint(matrix[1][0], len(matrix), matrix[0] + matrix[1])", expect="out"),
    Q(3, OUT, ["['a', 'b', 'c'] 3 cba", "['a', 'b', 'c'] 3 abc", "['a,b', 'c'] 2 cba", "['a', 'b', 'c'] 5 cba"], 0,
      "`replace` turns the semicolon into a comma, and `split` gives three parts. "
      "`parts[::-1]` reverses them, and `join` makes cba.",
      code='text = "a,b;c"\ntext = text.replace(";", ",")\nparts = text.split(",")\nprint(parts, len(parts), "".join(parts[::-1]))',
      expect="out"),
    # ---- Block 4 (10)
    Q(4, OUT, ["9 8 1", "6 8 1", "9 6 1", "9 8 9"], 0,
      "The default exponent is 2, so `pw(3)` is 9. `pw(2, 3)` is 8. Keyword arguments can come in any order, so `pw(exp=0, base=9)` is 1.",
      code="def pw(base, exp=2):\n    return base ** exp\n\nprint(pw(3), pw(2, 3), pw(exp=0, base=9))", expect="out"),
    Q(4, OUT, ["[0, 1]", "[0, 0]", "[1, 2]", "[]"], 0,
      "The function appends the current length of the list. The first call adds 0, and the second call adds 1.",
      code="def inc(lst):\n    lst.append(len(lst))\n\nnums = []\ninc(nums)\ninc(nums)\nprint(nums)", expect="out"),
    Q(4, OUT, ["None", "8", "4", "TypeError"], 0,
      "The function computes `x * 2` but has no `return`. So it gives back None.",
      code="def f(x):\n    x * 2\n\nprint(f(4))", expect="out"),
    Q(4, "What happens when the following code runs?",
      ["NameError", "3", "None", "UnboundLocalError"], 0,
      "The variable `v` exists only inside the function. Outside it, the name is not defined, so Python raises NameError.",
      code="def f():\n    v = 3\n    return v\n\nf()\nprint(v)", expect="exc"),
    Q(4, OUT, ["12 -1 -1", "12 -1 0", "12 1 -1", "12 ValueError -1"], 0,
      "`int(\"12\")` works. `int(\"1x\")` and `int(\"\")` both raise ValueError, so the function returns -1 each time.",
      code='def parse(s):\n    try:\n        return int(s)\n    except ValueError:\n        return -1\n\nprint(parse("12"), parse("1x"), parse(""))',
      expect="out"),
    Q(4, OUT, ["a c d", "a b c d", "a c", "a d"], 0,
      "a prints first. Then 1 / 0 raises ZeroDivisionError, so b is skipped. "
      "The `except` block prints c, and `finally` prints d.",
      code='try:\n    print("a")\n    x = 1 / 0\n    print("b")\nexcept ZeroDivisionError:\n    print("c")\nfinally:\n    print("d")',
      expect="out"),
    Q(4, "Which of the following statements are true? (Select two answers)",
      ["A function with no `return` gives back None.", "`return` ends the function at once.",
       "A function can be called before it is defined.", "Parameters with defaults must come first."], [0, 1],
      "A call needs the function to be defined first. Parameters with defaults come after the required ones.",
      multi=True, prose=True),
    Q(4, OUT, ["4", "3", "7", "5"], 0,
      "The calls use 7, 5, 3 and 1, and each adds 1. The next value is -1, so it returns 0. The total is 4.",
      code="def c(n):\n    if n <= 0:\n        return 0\n    return 1 + c(n - 2)\n\nprint(c(7))", expect="out"),
    Q(4, OUT, ["err no 2.0", "err no 2", "err 2.0", "no 2.0"], 0,
      "The first call raises ZeroDivisionError with the message no. The `except` block prints it. "
      "Then 4 / 2 gives the float 2.0.",
      code='def div(a, b):\n    if b == 0:\n        raise ZeroDivisionError("no")\n    return a / b\n\ntry:\n    div(1, 0)\nexcept ZeroDivisionError as e:\n    print("err", e)\nprint(div(4, 2))',
      expect="out"),
    Q(4, OUT, ["4 9 (1, 2)", "9 4 (1, 2)", "4 9 (2, 1)", "4 9 1 2"], 0,
      "The function returns the smaller value first and then the larger one. `mm(9, 4)` unpacks to 4 and 9. "
      "`mm(b=1, a=2)` returns the tuple (1, 2).",
      code="def mm(a, b):\n    return min(a, b), max(a, b)\n\nlo, hi = mm(9, 4)\nprint(lo, hi, mm(b=1, a=2))", expect="out"),
]

# ----------------------------------------------------------------- EXAM H
EXAM_H = [
    # ---- Block 1 (6)
    Q(1, OUT, ["go!?", "go !?", "go ! ?", "go!?."], 0,
      "The first print ends with an empty string, so nothing separates it from the next. "
      "The second print joins ! and ? with an empty separator.",
      code='print("go", end="")\nprint("!", "?", sep="")', expect="out"),
    Q(1, "What is the output if the user enters two lines containing `5` and `7` respectively?",
      ["57 35 True", "12 35 True", "57 35 False", "57 12 True"], 0,
      "Adding the two strings joins them, giving 57. `int()` makes numbers, so the product is 35. "
      "Strings compare by character, and \"5\" comes before \"7\".",
      code="a = input()\nb = input()\nprint(a + b, int(a) * int(b), a < b)", stdin=["5", "7"], expect="out"),
    Q(1, "Which of the following variable names are illegal? (Select two answers)",
      ["user name", "None", "_ok", "n2"], [0, 1],
      "A name cannot contain a space, and `None` is a reserved word. `_ok` and `n2` are legal.",
      multi=True, check=lambda q: illegal_names(q["options"])),
    Q(1, OUT, ["1 5 18", "1 9 18", "5 5 18", "1 5 36"], 0,
      "In the first, 2 ** 4 is 16, then 16 // 3 is 5, then 5 % 4 is 1. "
      "Subtraction runs from the left, so 10 - 3 - 2 is 5. Power comes first, so 2 * 3 ** 2 is 18.",
      code="print(2 ** 4 // 3 % 4, 10 - 3 - 2, 2 * 3 ** 2)", expect="out"),
    Q(1, OUT, ["3 1 True", "3 1 False", "3.0 1 True", "3 3 True"], 0,
      "10 // 3 is 3 and 10 % 3 is 1. The last test checks 3 * 3 + 1 == 10, which is True.",
      code="x = 10\ny = 3\nprint(x // y, x % y, x // y * y + x % y == x)", expect="out"),
    Q(1, OUT, ["True False True False", "True True True False", "True False False False",
               "False False True False"], 0,
      "10 > 5 is True. The `and` needs both sides true, and 5 > 10 is false. The `or` needs only one, so it is True. "
      "`not` turns True into False.",
      code="print(10 > 5, 10 > 5 and 5 > 10, 10 > 5 or 5 > 10, not 10 > 5)", expect="out"),
    # ---- Block 2 (10)
    Q(2, OUT, ["1 3 5", "1 3 5 7", "1 2 3 4 5", "3 5"], 0,
      "range(1, 6, 2) starts at 1 and adds 2 each time. It gives 1, 3 and 5.",
      code='for i in range(1, 6, 2):\n    print(i, end=" ")', expect="out"),
    Q(2, OUT, ["-1", "1", "0", "-2"], 0,
      "x goes 5, 3, 1, then -1. At 1 the test `x > 0` is still true, so one more step gives -1.",
      code="x = 5\nwhile x > 0:\n    x -= 2\nprint(x)", expect="out"),
    Q(2, OUT, ["ABC", "abc", "A B C", "CBA"], 0,
      "A `for` loop can walk through the characters of a string. Each one is turned to upper case, and `end` is empty.",
      code='for ch in "abc":\n    print(ch.upper(), end="")', expect="out"),
    Q(2, OUT, ["1 2 2 1 3 3", "1 2 2 1", "3 3", "1 2 3 3"], 0,
      "A pair prints when i + j is a multiple of 3. That happens for 1 and 2, for 2 and 1, and for 3 and 3.",
      code='for i in range(1, 4):\n    for j in range(1, 4):\n        if (i + j) % 3 == 0:\n            print(i, j, end=" ")',
      expect="out"),
    Q(2, OUT, ["big", "huge", "big huge", "small"], 0,
      "8 is greater than 5, so the first branch runs. In an `if` and `elif` chain, only the first true branch runs.",
      code='n = 8\nif n > 5:\n    print("big")\nelif n > 7:\n    print("huge")\nelse:\n    print("small")',
      expect="out"),
    Q(2, "Which of the following statements about `while` are true? (Select two answers)",
      ["The condition is checked before each pass.", "The body always runs at least once.",
       "The `else` block runs when the condition becomes false.", "A `while` loop needs `break` to end."],
      [0, 2],
      "If the condition is false at the start, the body never runs. A loop can also end when its condition becomes false.",
      multi=True, prose=True),
    Q(2, OUT, ["2 4 6", "2 4 6 8", "1 3 5", "2 4"], 0,
      "i is raised first. `continue` skips the odd values. At 8, the test `i > 6` is true, so `break` ends the loop. "
      "The values 2, 4 and 6 print.",
      code='i = 0\nwhile i < 10:\n    i += 1\n    if i % 2:\n        continue\n    if i > 6:\n        break\n    print(i, end=" ")',
      expect="out"),
    Q(2, OUT, ["5", "none 5", "none 6", "4"], 0,
      "The squares of 2, 3 and 4 are 4, 9 and 16, which are all below 21. At 5, the square is 25, so `break` runs. "
      "The `else` is skipped, and n stays 5.",
      code='for n in range(2, 6):\n    if n * n > 20:\n        break\nelse:\n    print("none")\nprint(n)',
      expect="out"),
    Q(2, OUT, ["7", "9", "6", "12"], 0,
      "For i = 0 every product is 0. For i = 1 the inner loop adds 1 and 2. For i = 2 it adds 4. "
      "The total is 7.",
      code="total = 0\nfor i in range(3):\n    for j in range(i, 3):\n        total += i * j\nprint(total)",
      expect="out"),
    Q(2, OUT, ["4 0", "4 1", "3 0", "4 4"], 0,
      "Each pass removes the last digit and counts it. The number has four digits, so c is 4. After the last pass, n is 0.",
      code="n = 1234\nc = 0\nwhile n > 0:\n    n //= 10\n    c += 1\nprint(c, n)", expect="out"),
    # ---- Block 3 (9)
    Q(3, OUT, ["[20, 25, 30]", "[20, 30, 25]", "[10, 25, 20, 30]", "[25, 20, 30]"], 0,
      "`pop()` removes 40, and `pop(0)` removes 10. That leaves [20, 30]. `insert(1, 25)` puts 25 at index 1.",
      code="l = [10, 20, 30, 40]\nl.pop()\nl.pop(0)\nl.insert(1, 25)\nprint(l)", expect="out"),
    Q(3, OUT, ["[[1, 2, 3], [1, 2, 3]] 3", "[[1, 2, 3], [1, 2]] 3", "[[1, 2, 3], [1, 2, 3]] 2",
               "[[1, 2], [1, 2]] 2"], 0,
      "Both items of `b` are the same list object `a`. Appending through one shows in both.",
      code="a = [1, 2]\nb = [a, a]\nb[0].append(3)\nprint(b, len(b[1]))", expect="out"),
    Q(3, OUT, ["(1, 2, 3) 3 (3, 2, 1) True", "(1, 2, 3) 3 (1, 2, 3) True", "[1, 2, 3] 3 [3, 2, 1] True",
               "(1, 2, 3) 3 (3, 2, 1) False"], 0,
      "Adding two tuples makes a new tuple of three items. A slice with step -1 reverses it. The test `2 in t` is True.",
      code="t = (1, 2) + (3,)\nprint(t, len(t), t[::-1], 2 in t)", expect="out"),
    Q(3, OUT, ["{'a': 3, 'b': 1, 'c': 1}", "{'a': 1, 'b': 1, 'c': 1}", "{'a': 3, 'b': 2, 'c': 1}", "{'a': 5}"], 0,
      "`get(w, 0)` gives the current count or 0 for a new word. The word a appears three times, and b and c appear once.",
      code='d = {}\nfor w in ["a", "b", "a", "c", "a"]:\n    d[w] = d.get(w, 0) + 1\nprint(d)', expect="out"),
    Q(3, OUT, ["True LEVEL l3v3l 2", "True level l3v3l 2", "False LEVEL l3v3l 2", "True LEVEL l3v3l 3"], 0,
      "The word reads the same reversed, so the first test is True. `upper()` and `replace` give LEVEL and l3v3l. "
      "The first v is at index 2.",
      code='s = "level"\nprint(s == s[::-1], s.upper(), s.replace("e", "3"), s.index("v"))', expect="out"),
    Q(3, "Which of the following lines raise an error? (Select two answers)",
      ["d['b']", "lst[1]", "lst[2]", "d.get('b')"], [0, 2],
      "A missing key raises KeyError with square brackets. Index 2 is out of range for a list of two items. "
      "`get` returns None instead of raising an error.",
      code="d = {'a': 1}\nlst = [1, 2]", multi=True, check=raises_any),
    Q(3, OUT, ["['apple', 'fig', 'pear'] 1", "['fig', 'apple', 'pear'] 0", "['apple', 'fig', 'pear'] 0",
               "['apple', 'pear', 'fig'] 1"], 0,
      "`sort()` puts the words in alphabetical order. The word fig is then at index 1.",
      code='words = ["pear", "fig", "apple"]\nwords.sort()\nprint(words, words.index("fig"))', expect="out"),
    Q(3, OUT, ["{'x': 10, 'y': 20} [10, 20]", "{'x': 1, 'y': 2} [10, 20]", "{'x': 10, 'y': 20} [1, 2]",
               "{'x': 1, 'y': 2} [1, 2]"], 0,
      "Changing the value of an existing key during the loop is allowed. Both values are multiplied by 10.",
      code='d = {"x": 1, "y": 2}\nfor k, v in d.items():\n    d[k] = v * 10\nprint(d, list(d.values()))',
      expect="out"),
    Q(3, OUT, ["abc 123 6", "123 abc 6", "abc 123 3", "abc 321 6"], 0,
      "Digits go to one string and letters go to the other, in order. The original string has six characters.",
      code='s = "a1b2c3"\ndigits = ""\nletters = ""\nfor ch in s:\n    if ch.isdigit():\n        digits += ch\n    else:\n        letters += ch\nprint(letters, digits, len(s))',
      expect="out"),
    # ---- Block 4 (10)
    Q(4, OUT, ["17 22 15", "17 22 12", "13 22 15", "17 17 15"], 0,
      "`f(1)` uses both defaults: 10 + 5 + 2 is 17. `f(1, 2)` is 10 + 10 + 2, which is 22. "
      "`f(1, c=0)` is 10 + 5 + 0, which is 15.",
      code="def f(a, b=1, c=2):\n    return a * 10 + b * 5 + c\n\nprint(f(1), f(1, 2), f(1, c=0))", expect="out"),
    Q(4, OUT, ["[2, 1]", "[1, 2]", "None", "[1, 1]"], 0,
      "The function changes the list that was passed in. The two items swap places, so the caller sees [2, 1].",
      code="def swap(p):\n    p[0], p[1] = p[1], p[0]\n\nv = [1, 2]\nswap(v)\nprint(v)", expect="out"),
    Q(4, OUT, ["5 3", "4 2", "5 2", "3 3"], 0,
      "The first call returns 2, and the second returns 3. Their sum is 5. After both calls, the global x is 3.",
      code="x = 1\n\ndef f():\n    global x\n    x = x + 1\n    return x\n\nprint(f() + f(), x)", expect="out"),
    Q(4, OUT, ["None yes", "no yes", "yes yes", "None None"], 0,
      "The number 0 is false, so `g(0)` reaches the end with no `return` and gives None. `g(5)` returns yes.",
      code='def g(a):\n    if a:\n        return "yes"\n\nprint(g(0), g(5))', expect="out"),
    Q(4, OUT, ["4.0 f z f", "4.0 z f", "4.0 f z", "4 f z f"], 0,
      "For v = 2, the division works, so the `else` block prints 4.0. For v = 0, the `except` block prints z. "
      "The `finally` block prints f both times.",
      code='for v in [2, 0]:\n    try:\n        r = 8 / v\n    except ZeroDivisionError:\n        print("z", end=" ")\n    else:\n        print(r, end=" ")\n    finally:\n        print("f", end=" ")',
      expect="out"),
    Q(4, OUT, ["V", "T", "T V", "The program crashes"], 0,
      "The inner `int(\"x\")` raises ValueError. The inner `except TypeError` does not match, so the error moves out. "
      "The outer `except ValueError` catches it.",
      code='try:\n    try:\n        int("x")\n    except TypeError:\n        print("T")\nexcept ValueError:\n    print("V")',
      expect="out"),
    Q(4, "Which of the following calls are valid? (Select two answers)",
      ["f(1, 2, 3)", "f(c=1, a=2)", "f()", "f(1, 2, 3, 4)"], [0, 1],
      "`a` is required, and b and c are optional. Keyword arguments can come in any order. "
      "`f()` is missing a, and `f(1, 2, 3, 4)` has too many arguments.",
      code="def f(a, b=0, c=0):\n    return a + b + c", multi=True, check=valid_calls),
    Q(4, OUT, ["13", "21", "8", "7"], 0,
      "The Fibonacci sequence runs 0, 1, 1, 2, 3, 5, 8, 13. So `fib(7)` is 13.",
      code="def fib(n):\n    if n <= 1:\n        return n\n    return fib(n - 1) + fib(n - 2)\n\nprint(fib(7))",
      expect="out"),
    Q(4, OUT, ["E: missing 3", "E: missing", "missing 3", "E: None 3"], 0,
      "`need(None)` raises ValueError with the message missing. The `except` block prints it with `e`. "
      "Then `need(3)` returns 3.",
      code='def need(x):\n    if x is None:\n        raise ValueError("missing")\n    return x\n\ntry:\n    need(None)\nexcept ValueError as e:\n    print("E:", e)\nprint(need(3))',
      expect="out"),
    Q(4, OUT, ["7 12 10", "12 7 10", "7 12 7", "7 12 (7, 10)"], 0,
      "The function returns the sum and the product as a tuple. `pair(3, 4)` unpacks into 7 and 12. "
      "`pair(2, 5)[1]` takes the second item of (7, 10), which is 10.",
      code="def pair(a, b):\n    return a + b, a * b\n\ns, p = pair(3, 4)\nprint(s, p, pair(2, 5)[1])", expect="out"),
]
