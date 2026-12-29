"""
PCEP Practice Exams - question bank for Exam C and Exam D.
Hoodtronics LLC — Indianapolis, IN

This file is read by scripts/build_exams.py. Do not run it on its own.
Each exam has 35 questions: 6 in Block 1, 10 in Block 2, 9 in Block 3, 10 in Block 4.
The first option listed is the correct one. The build script shuffles the options.
"""
from build_exams import (Q, NUM_WORD, run, illegal_names, raises_in_option,
                         infinite_loops)


def legal_names(q):
    hits = set()
    for i, name in enumerate(q["options"]):
        try:
            compile(name + " = 1", "<n>", "exec")
            hits.add(i)
        except SyntaxError:
            pass
    return hits


def bad_calls(q):
    """Indexes of option calls that raise TypeError for the function in q['code']."""
    hits = set()
    for i, opt in enumerate(q["options"]):
        _, exc, _ = run(q["code"] + "\nprint(" + opt + ")")
        if exc == "TypeError":
            hits.add(i)
    return hits


OUT = "What is the output of the following code?"

# ----------------------------------------------------------------- EXAM C
EXAM_C = [
    # ---- Block 1 (6)
    Q(1, OUT, ["AB/C", "A B/C", "AB C", "A/B/C"], 0,
      "The first print ends with an empty string, so no newline follows. "
      "The second print joins B and C with a slash.",
      code='print("A", end="")\nprint("B", "C", sep="/")', expect="out"),
    Q(1, "What is the output if the user enters two lines containing `4` and `5` respectively?",
      ["45", "9", "4 5", "TypeError"], 0,
      "`input()` always returns text. Adding two strings joins them, so the result is 45.",
      code="x = input()\ny = input()\nprint(x + y)", stdin=["4", "5"], expect="out"),
    Q(1, "Which of the following variable names are legal? (Select two answers)",
      ["_count", "max_value", "while", "9lives"], [0, 1],
      "`while` is a reserved word. A name cannot start with a digit. "
      "`_count` and `max_value` follow the naming rules.",
      multi=True, check=legal_names),
    Q(1, OUT, ["3.5 3 -4", "3.5 3 -3", "3 3 -3", "3.5 4 -4"], 0,
      "`/` always gives a float, so 7 / 2 is 3.5. `//` rounds down. "
      "That makes 7 // 2 equal to 3, and -7 // 2 equal to -4.",
      code="print(7 / 2, 7 // 2, -7 // 2)", expect="out"),
    Q(1, OUT, ["512", "64", "36", "16"], 0,
      "The `**` operator groups from the right. So 3 ** 2 is evaluated first and gives 9. "
      "Then 2 ** 9 is 512.",
      code="print(2 ** 3 ** 2)", expect="out"),
    Q(1, OUT, ["2 4 0", "2 0 0", "2 4 3", "1 4 0"], 0,
      "`%` gives the remainder. 10 divided by 4 leaves 2. "
      "4 is smaller than 10, so the remainder is 4. 9 divides by 3 exactly, so the remainder is 0.",
      code="print(10 % 4, 4 % 10, 9 % 3)", expect="out"),
    # ---- Block 2 (10)
    Q(2, OUT, ["3", "done 3", "done 5", "5"], 0,
      "When i reaches 3, the `break` runs. The `else` of a loop is skipped after a `break`. "
      "Only the last print runs, and it shows 3.",
      code='i = 0\nwhile i < 5:\n    i += 1\n    if i == 3:\n        break\nelse:\n    print("done")\nprint(i)',
      expect="out"),
    Q(2, OUT, ["none 3", "3", "none 1", "none"], 0,
      "The value 5 is never in the list, so the `break` never runs. "
      "The `else` block runs and prints none. The variable n keeps its last value, 3.",
      code='for n in [1, 2, 3]:\n    if n == 5:\n        break\nelse:\n    print("none")\nprint(n)',
      expect="out"),
    Q(2, OUT, ["6", "9", "3", "5"], 0,
      "The inner loop runs 3 times for i = 0, 2 times for i = 1, and once for i = 2. "
      "That is 3 + 2 + 1 = 6.",
      code="n = 0\nfor i in range(3):\n    for j in range(i, 3):\n        n += 1\nprint(n)",
      expect="out"),
    Q(2, OUT, ["[1, 4, 7]", "[1, 4, 7, 10]", "[1, 3, 6, 9]", "[4, 7, 10]"], 0,
      "The range starts at 1 and adds 3 each time. The next value, 10, equals the stop value. "
      "The stop value is never included.",
      code="print(list(range(1, 10, 3)))", expect="out"),
    Q(2, OUT, ["pass not top", "pass top", "not top", "pass"], 0,
      "The first `if` is true, so pass prints. The second `if` is false, so its `else` runs. "
      "That prints not top.",
      code='score = 85\nif score >= 70:\n    print("pass", end=" ")\nif score >= 90:\n    print("top", end=" ")\nelse:\n    print("not top", end=" ")',
      expect="out"),
    Q(2, OUT, ["2", "3", "0", "NameError"], 0,
      "After the loop ends, the loop variable keeps its last value. `range(3)` produces 0, 1 and 2. "
      "So i is 2.",
      code="for i in range(3):\n    pass\nprint(i)", expect="out"),
    Q(2, OUT, ["8", "7", "6", "10"], 0,
      "count goes 2, 4, 6, 8. At 8 the test 8 > 7 is true, so the `break` runs. "
      "The last value, 8, is printed.",
      code="count = 0\nwhile True:\n    count += 2\n    if count > 7:\n        break\nprint(count)",
      expect="out"),
    Q(2, "How many stars does the following code send to the console?",
      ["zero", "three", "six", "nine"], 2,
      "The first pass prints one star. The second prints two and the third prints three. "
      "That is 1 + 2 + 3 = 6 stars.",
      code='for i in range(1, 4):\n    print("*" * i)',
      expect=lambda out: NUM_WORD[out.count("*")]),
    Q(2, "Which of the following snippets never finishes?",
      ["n = 4\nwhile n > 0:\n    n += 1",
       "n = 4\nwhile n > 0:\n    n -= 1",
       "while 3 < 2:\n    pass",
       'for c in "abc":\n    pass'], 0,
      "In the first snippet n only grows, so `n > 0` stays true forever. "
      "In the others the test turns false, the test is false at the start, or the sequence runs out.",
      check=infinite_loops),
    Q(2, OUT, ["9", "7", "12", "5"], 0,
      "Each letter a adds 2 and the letter b adds 5. The letters a, a and b give 2 + 2 + 5, which is 9.",
      code='total = 0\nfor ch in "aab":\n    if ch == "a":\n        total += 2\n    else:\n        total += 5\nprint(total)',
      expect="out"),
    # ---- Block 3 (9)
    Q(3, OUT, ["[2, 3]", "[1, 2]", "[2, 3, 4]", "[3, 4]"], 0,
      "`pop()` with no argument removes the last item, 4. `pop(0)` removes the first item, 1. "
      "The list left is [2, 3].",
      code="lst = [1, 2, 3, 4]\nlst.pop()\nlst.pop(0)\nprint(lst)", expect="out"),
    Q(3, OUT, ["[1, 2] [1, 2, 3, 4]", "[1, 2] [1, 2, 3]", "[1, 2, 3, 4] [1, 2, 3, 4]",
               "[1, 2, 3] [1, 2, 3, 4]"], 0,
      "`a[:]` makes a separate copy, so `b` is not linked to `a`. "
      "`c = b` is only a second name for `b`. Both appends reach the same list.",
      code="a = [1, 2]\nb = a[:]\nb.append(3)\nc = b\nc.append(4)\nprint(a, b)", expect="out"),
    Q(3, "Which snippet raises a TypeError because strings cannot be changed?",
      ['s = "abc"\ns[0] = "x"', 's = "abc"\nprint(s[0])', 's = "abc"\nprint(s + "d")',
       's = "abc"\nprint(s.upper())'], 0,
      "A string is immutable. Assigning to one of its characters raises TypeError. "
      "Reading, joining and `upper()` all build new values without changing the original.",
      check=raises_in_option("TypeError")),
    Q(3, OUT, ["6", "5", "{'b': 5}", "1"], 0,
      'The first lookup, `d["a"]`, gives the inner dictionary. The second lookup gives 5. '
      "Adding 1 makes 6.",
      code='d = {"a": {"b": 5}}\nprint(d["a"]["b"] + 1)', expect="out"),
    Q(3, OUT, ["x 1 y 2", "x y 1 2", "1 x 2 y", "x y"], 0,
      "`items()` gives one key and value pair per pass. Each pass prints its key, then its value. "
      "The pairs come out in the order they were added.",
      code='d = {"x": 1, "y": 2}\nfor k, v in d.items():\n    print(k, v, end=" ")',
      expect="out"),
    Q(3, OUT, ["yth n", "pyth n", "yth o", "ytho n"], 0,
      "The slice `s[1:4]` takes positions 1, 2 and 3, which are y, t and h. "
      "The index -1 is the last letter, n.",
      code='s = "python"\nprint(s[1:4], s[-1])', expect="out"),
    Q(3, OUT, ["[3, 5, 8] [5, 3, 8]", "[3, 5, 8] [3, 5, 8]", "[5, 3, 8] [3, 5, 8]",
               "None [3, 5, 8]"], 0,
      "`sorted()` returns a new sorted list. It leaves the original list unchanged.",
      code="lst = [5, 3, 8]\nprint(sorted(lst), lst)", expect="out"),
    Q(3, OUT, ["6 4", "4 6", "5 6", "6 5"], 0,
      "Unpacking matches the names to the items by position. So a is 4, b is 5 and c is 6. "
      "The print shows c first, then a.",
      code="t = (4, 5, 6)\na, b, c = t\nprint(c, a)", expect="out"),
    Q(3, OUT, ["0 {'a': 1}", "None {'a': 1}", "0 {}", "1 {}"], 0,
      'The key "z" is missing, so `pop` returns its default value, 0. '
      "It does not raise an error, and the dictionary is unchanged.",
      code='d = {"a": 1}\nprint(d.pop("z", 0), d)', expect="out"),
    # ---- Block 4 (10)
    Q(4, OUT, ["*go* #go#", "*go* *go*", "go go", "#go# #go#"], 0,
      'The first call leaves out m, so it uses the default "*". '
      'The second call passes "#" in its place.',
      code='def tag(t, m="*"):\n    return m + t + m\n\nprint(tag("go"), tag("go", "#"))',
      expect="out"),
    Q(4, OUT, ["None", "3", "0", "An error is raised"], 0,
      "The function calculates a sum but never uses `return`. "
      "A function without `return` gives back None.",
      code="def add(a, b):\n    s = a + b\n\nprint(add(1, 2))", expect="out"),
    Q(4, OUT, ["hi 6", "6", "hi 5", "hi None"], 0,
      "Calling `f()` prints hi and returns 5. Then x + 1 is 6.",
      code='def f():\n    print("hi")\n    return 5\n\nx = f()\nprint(x + 1)', expect="out"),
    Q(4, "Which of the following calls raise a TypeError? (Select two answers)",
      ["box(1)", "box(1, 2)", "box(d=3, w=1, h=2)", "box(1, 2, 3, 4)"], [0, 3],
      "`w` and `h` are required, so `box(1)` is missing `h`. `box(1, 2, 3, 4)` gives one value too many. "
      "The other two calls are valid.",
      code="def box(w, h, d=1):\n    return w * h * d", multi=True, check=bad_calls),
    Q(4, OUT, ["2 1", "2 2", "1 1", "1 2"], 0,
      "The assignment inside `f` creates a new local x. The global x stays 1. "
      "So the call returns 2 and the global prints 1.",
      code="x = 1\n\ndef f():\n    x = 2\n    return x\n\nprint(f(), x)", expect="out"),
    Q(4, OUT, ["K", "E", "K E", "KeyError"], 0,
      "A missing key raises KeyError. The first matching `except` runs, and only one block runs.",
      code='try:\n    d = {}\n    print(d["k"])\nexcept KeyError:\n    print("K")\nexcept Exception:\n    print("E")',
      expect="out"),
    Q(4, OUT, ["L", "I", "L I", "The program crashes"], 0,
      "IndexError is a kind of LookupError. The first `except` that matches runs, so L prints. "
      "The second block is never reached.",
      code='try:\n    print([][0])\nexcept LookupError:\n    print("L")\nexcept IndexError:\n    print("I")',
      expect="out"),
    Q(4, OUT, ["6 x 3", "6 3", "x 6 3", "6 x"], 0,
      "6 // 1 gives 6. For n = 0 the division raises ZeroDivisionError, so x prints. "
      "Then 6 // 2 gives 3.",
      code='for n in [1, 0, 2]:\n    try:\n        print(6 // n, end=" ")\n    except ZeroDivisionError:\n        print("x", end=" ")',
      expect="out"),
    Q(4, OUT, ["3 2 1", "1 2 3", "3 2 1 0", "0 1 2 3"], 0,
      "The print runs before the recursive call, so the numbers appear going down. "
      "When n reaches 0 the function returns without printing.",
      code='def down(n):\n    if n == 0:\n        return\n    print(n, end=" ")\n    down(n - 1)\n\ndown(3)',
      expect="out"),
    Q(4, OUT, ["12", "8", "6", "TypeError"], 0,
      "Keyword arguments match by name, so a is 4 and b is 3. The product is 12.",
      code="def f(a, b=2):\n    return a * b\n\nprint(f(b=3, a=4))", expect="out"),
]

# ----------------------------------------------------------------- EXAM D
EXAM_D = [
    # ---- Block 1 (6)
    Q(1, OUT, ["a-b cd!", "a-b c d!", "a b cd!", "a-b cd !"], 0,
      "The first print joins a and b with a hyphen. The second print uses an empty separator, so cd stays joined. "
      "Its `end` adds an exclamation mark.",
      code='print("a", "b", sep="-")\nprint("c", "d", sep="", end="!")', expect="out"),
    Q(1, "What is the output if the user enters two lines containing `3` and `4` respectively?",
      ["7 34", "7 7", "34 7", "34 34"], 0,
      "`int()` turns the text into numbers, so adding them gives 7. "
      "Adding the original strings joins them into 34.",
      code="a = input()\nb = input()\nprint(int(a) + int(b), a + b)", stdin=["3", "4"], expect="out"),
    Q(1, "Which of the following variable names are illegal? (Select two answers)",
      ["total$", "My Var", "_a", "x2"], [0, 1],
      "A name cannot contain a dollar sign or a space. `_a` and `x2` are legal.",
      multi=True, check=lambda q: illegal_names(q["options"])),
    Q(1, OUT, ["4 1 4.5", "4 1 4", "4.5 1 4", "5 1 4.5"], 0,
      "`//` rounds down, so 9 // 2 is 4. `%` gives the remainder, 1. "
      "`/` keeps the fraction, so 9 / 2 is 4.5.",
      code="print(9 // 2, 9 % 2, 9 / 2)", expect="out"),
    Q(1, OUT, ["True False False", "True True False", "False False True", "True False True"], 0,
      "x is 4, so `x > 2 and x < 6` is True. `x < 2 or x > 6` is False. "
      "`not x == 4` turns True into False.",
      code="x = 4\nprint(x > 2 and x < 6, x < 2 or x > 6, not x == 4)", expect="out"),
    Q(1, OUT, ["2 7 5 8", "2 7 5 3", "3 7 5 8", "2 7 4 8"], 0,
      "6 is 110 and 3 is 011 in binary. AND gives 010, which is 2. OR gives 111, which is 7. "
      "XOR gives 101, which is 5. `1 << 3` shifts the 1 left three places, giving 8.",
      code="print(6 & 3, 6 | 3, 6 ^ 3, 1 << 3)", expect="out"),
    # ---- Block 2 (10)
    Q(2, OUT, ["013", "0123", "01", "03"], 0,
      "`continue` skips the print when i is 2. So the digits 0, 1 and 3 appear.",
      code='for i in range(4):\n    if i == 2:\n        continue\n    print(i, end="")',
      expect="out"),
    Q(2, OUT, ["13", "9", "10", "5"], 0,
      "n goes 1, 5, 9, 13. At 9 the test 9 < 10 is true, so n becomes 13. "
      "Then the test fails, and 13 is printed.",
      code="n = 1\nwhile n < 10:\n    n += 4\nprint(n)", expect="out"),
    Q(2, OUT, ["6", "nope 6", "nope 2", "4"], 0,
      "The value 6 is divisible by 3, so the `break` runs. The `else` block is skipped. "
      "The variable x still holds 6.",
      code='for x in [2, 4, 6]:\n    if x % 3 == 0:\n        break\nelse:\n    print("nope")\nprint(x)',
      expect="out"),
    Q(2, OUT, ["[2, 6, 10]", "[2, 6, 10, 14]", "[2, 6]", "[6, 10]"], 0,
      "The range starts at 2 and adds 4 each time. The next value, 14, is past the stop value 11.",
      code="print(list(range(2, 11, 4)))", expect="out"),
    Q(2, "How many hash signs does the following code send to the console?",
      ["zero", "three", "six", "ten"], 2,
      "The inner loop runs 0, 1, 2 and 3 times. That is 0 + 1 + 2 + 3 = 6 hash signs.",
      code='for i in range(4):\n    for j in range(i):\n        print("#", end="")',
      expect=lambda out: NUM_WORD[out.count("#")]),
    Q(2, OUT, ["warm", "mild", "hot", "cold"], 0,
      "20 is not below 10 and not below 20, so the first two tests fail. "
      "20 is below 30, so warm prints.",
      code='t = 20\nif t < 10:\n    print("cold")\nelif t < 20:\n    print("mild")\nelif t < 30:\n    print("warm")\nelse:\n    print("hot")',
      expect="out"),
    Q(2, OUT, ["0 0 1 0 2 0", "0 0 0 1 0 2", "0 0 1 0", "0 0 0 1 1 0"], 0,
      "The `break` leaves only the inner loop. Each outer pass prints once, when j is 0. "
      "So the output is the pairs 0 0, 1 0 and 2 0.",
      code='for i in range(3):\n    for j in range(3):\n        if j == 1:\n            break\n        print(i, j, end=" ")',
      expect="out"),
    Q(2, OUT, ["ok 0", "ok 3", "ok -1", "Nothing is printed"], 0,
      "The number 0 counts as false, so the loop stops when k reaches 0. "
      "There was no `break`, so the `else` block prints ok 0.",
      code='k = 3\nwhile k:\n    k -= 1\nelse:\n    print("ok", k)', expect="out"),
    Q(2, "Which of the following loops never ends?",
      ["n = 1\nwhile n != 10:\n    n += 2",
       "n = 0\nwhile n < 10:\n    n += 2",
       "while 0:\n    pass",
       'for ch in "abc":\n    pass'], 0,
      "In the first loop n takes the values 1, 3, 5, and so on. It never equals 10, so the loop never stops.",
      check=infinite_loops),
    Q(2, "What does the `pass` statement do?",
      ["It does nothing and works as a placeholder",
       "It skips the rest of the current loop pass",
       "It leaves the loop completely",
       "It ends the program"], 0,
      "`pass` is an empty statement. It lets you write a block with no code yet. "
      "`continue` and `break` are the statements that change a loop.", prose=True),
    # ---- Block 3 (9)
    Q(3, OUT, ["[9, 1, 2]", "[9, 1, 2, 3]", "[1, 2, 3]", "[1, 2]"], 0,
      "`insert(0, 9)` puts 9 at the front, giving [9, 1, 2, 3]. `pop()` then removes the last item, 3.",
      code="lst = [1, 2, 3]\nlst.insert(0, 9)\nlst.pop()\nprint(lst)", expect="out"),
    Q(3, OUT, ["[1, 2] [7]", "[7] [7]", "[1, 2] [1, 2]", "[7] [1, 2]"], 0,
      "`y = x` gives the list a second name. Then `y = [7]` moves only the name y to a new list. "
      "The name x keeps the old list.",
      code="x = [1, 2]\ny = x\ny = [7]\nprint(x, y)", expect="out"),
    Q(3, "Which snippet raises a TypeError because tuples cannot be changed?",
      ["t = (1, 2)\nt[0] = 9", "t = (1, 2)\nprint(t[0])", "t = (1, 2)\nprint(t + (3,))",
       "t = (1, 2)\nprint(len(t))"], 0,
      "Assigning to a tuple item raises TypeError. Reading an item, joining two tuples and taking the length are all allowed.",
      check=raises_in_option("TypeError")),
    Q(3, OUT, ["{'a': 6}", "{'a': 1}", "{'a': 6, 'b': 2}", "{'b': 2}"], 0,
      '`d["a"] += 5` makes the value 6. `del d["b"]` removes the second pair. '
      "Only a: 6 is left.",
      code='d = {"a": 1, "b": 2}\nd["a"] += 5\ndel d["b"]\nprint(d)', expect="out"),
    Q(3, OUT, ["7 ['m', 'n']", "7 [3, 4]", "['m', 'n'] 7", "34 ['m', 'n']"], 0,
      "`values()` gives 3 and 4, and `sum` adds them to 7. `keys()` gives the keys m and n.",
      code='d = {"m": 3, "n": 4}\nprint(sum(d.values()), list(d.keys()))', expect="out"),
    Q(3, OUT, ["H 4 11", "h 4 11", "H 7 11", "H 4 10"], 0,
      '`upper()[0]` is the first capital letter, H. `find("o")` gives the first position of o, which is 4. '
      "The string has 11 characters, counting the space.",
      code='s = "hello world"\nprint(s.upper()[0], s.find("o"), len(s))', expect="out"),
    Q(3, OUT, ["None [1, 2, 3]", "[1, 2, 3] [1, 2, 3]", "None [3, 1, 2]", "[1, 2, 3] None"], 0,
      "`sort()` changes the list in place and returns None. "
      "So the first value is None, and the list is now sorted.",
      code="lst = [3, 1, 2]\nprint(lst.sort(), lst)", expect="out"),
    Q(3, OUT, ["6 2 3", "3 2 3", "6 3 2", "5 2 3"], 0,
      "`m[1][2]` is the third item of the second row, which is 6. "
      "`m` holds 2 rows, and each row holds 3 items.",
      code="m = [[1, 2, 3], [4, 5, 6]]\nprint(m[1][2], len(m), len(m[0]))", expect="out"),
    Q(3, OUT, ["(1, 3) (3, 4)", "(1, 3) (2, 3)", "(2, 4) (3, 4)", "(1, 2) (3, 4)"], 0,
      "A step of 2 takes every second item, starting with the first. "
      "The slice `[-2:]` takes the last two items.",
      code="t = (1, 2, 3, 4)\nprint(t[::2], t[-2:])", expect="out"),
    # ---- Block 4 (10)
    Q(4, OUT, ["hi you hi Al", "hi hi Al", "you hi Al", "hi you Al"], 0,
      'The first call uses the default name "you". The second call passes "Al".',
      code='def hi(name="you"):\n    return "hi " + name\n\nprint(hi(), hi("Al"))',
      expect="out"),
    Q(4, OUT, ["None", "5", "4", "An error is raised"], 0,
      "The function changes n but never uses `return`. So it gives back None.",
      code="def inc(n):\n    n += 1\n\nx = inc(4)\nprint(x)", expect="out"),
    Q(4, OUT, ["3 0", "3 3", "3.5 0", "3 0.0"], 0,
      "`7 // 2` is 3. The second call uses names, so a is 2 and b is 7. Then 2 // 7 is 0.",
      code="def f(a, b):\n    return a // b\n\nprint(f(7, 2), f(b=7, a=2))", expect="out"),
    Q(4, "Which of the following calls raise a TypeError? (Select two answers)",
      ["p()", "p(1)", "p(1, 2, 3)", "p(b=2, a=1)"], [0, 2],
      "`a` is required, so `p()` is missing it. `p(1, 2, 3)` gives one value too many. "
      "The other two calls are valid.",
      code="def p(a, b=1):\n    return a + b", multi=True, check=bad_calls),
    Q(4, "What happens when the following code runs?",
      ["NameError", "3", "None", "UnboundLocalError"], 0,
      "The variable y exists only inside `f`. Outside the function the name is not defined, so NameError is raised.",
      code="def f():\n    y = 3\n\nf()\nprint(y)", expect="exc"),
    Q(4, OUT, ["V", "Z", "Z V", "The program crashes"], 0,
      'The text "5x" is not a valid number, so `int()` raises ValueError. '
      "Only the matching `except` block runs.",
      code='try:\n    print(int("5x"))\nexcept ZeroDivisionError:\n    print("Z")\nexcept ValueError:\n    print("V")',
      expect="out"),
    Q(4, OUT, ["A", "Z", "A Z", "The program crashes"], 0,
      "ZeroDivisionError is a kind of ArithmeticError. The first `except` that matches runs, so A prints.",
      code='try:\n    print(1 / 0)\nexcept ArithmeticError:\n    print("A")\nexcept ZeroDivisionError:\n    print("Z")',
      expect="out"),
    Q(4, OUT, ["(1, 2) 1", "1 2 1", "(1, 2) 2", "[1, 2] 1"], 0,
      "`return 1, 2` returns a tuple. Printing the tuple shows (1, 2). Item 0 is 1.",
      code="def f():\n    return 1, 2\n\nr = f()\nprint(r, r[0])", expect="out"),
    Q(4, OUT, ["1 2 3", "3 2 1", "0 1 2 3", "1 2 3 0"], 0,
      "The print comes after the recursive call. The deepest call finishes first, so the numbers come out going up.",
      code='def up(n):\n    if n == 0:\n        return\n    up(n - 1)\n    print(n, end=" ")\n\nup(3)',
      expect="out"),
    Q(4, OUT, ["9", "3", "6", "1"], 0,
      "`global n` lets the function change the outer variable. Each call triples it: 1 becomes 3, then 9.",
      code="n = 1\n\ndef bump():\n    global n\n    n = n * 3\n\nbump()\nbump()\nprint(n)",
      expect="out"),
]
