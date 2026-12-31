#!/usr/bin/env python3
"""
PCEP Practice Exams - question bank and build script.
Hoodtronics LLC — Indianapolis, IN

Run from the repository root:  python scripts/build_exams.py

What it does:
  1. Verifies every code-based answer key by running the code.
  2. Checks that no sentence in the explanations exceeds 22 words.
  3. Writes js/exams-data.js (used by index.html).
  4. Writes docs/answer-key-exam-a.md through docs/answer-key-exam-h.md.

Exams C and D live in scripts/more_exams.py.
Exams E and F live in scripts/exams_e_f.py.
Exams G and H live in scripts/exams_g_h.py.
"""
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

BLOCKS = {
    1: "Computer Programming and Python Fundamentals",
    2: "Control Flow: Conditional Blocks and Loops",
    3: "Data Collections: Tuples, Dictionaries, Lists, and Strings",
    4: "Functions and Exceptions",
}
NUM_WORD = {0: "zero", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
            6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}


def run(code, stdin_lines=None, timeout=10):
    """Run code in an isolated interpreter. Return (normalized_out, exc_name, raw_out)."""
    data = "\n".join(stdin_lines or []) + "\n"
    proc = subprocess.run([sys.executable, "-I", "-c", code], input=data,
                          capture_output=True, text=True, timeout=timeout)
    exc = None
    if proc.returncode != 0:
        exc = proc.stderr.strip().splitlines()[-1].split(":")[0]
    return " ".join(proc.stdout.split()), exc, proc.stdout


def Q(block, text, options, answer, why, code=None, stdin=None,
      expect=None, multi=False, check=None, prose=False):
    """prose=True means the options are plain sentences, not code or output."""
    return {"block": block, "text": text, "code": code, "options": options,
            "answer": answer if isinstance(answer, list) else [answer],
            "why": why, "stdin": stdin, "expect": expect, "multi": multi,
            "check": check, "prose": prose}


# ---------------------------------------------------------------- helpers
def illegal_names(options):
    bad = set()
    for i, name in enumerate(options):
        try:
            compile(name + " = 1", "<n>", "exec")
        except SyntaxError:
            bad.add(i)
    return bad


def raises_in_option(exc_name):
    def _check(q):
        hits = set()
        for i, opt in enumerate(q["options"]):
            _, exc, _ = run(opt)
            if exc == exc_name:
                hits.add(i)
        return hits
    return _check


def value_error_exprs(q):
    hits = set()
    for i, opt in enumerate(q["options"]):
        _, exc, _ = run("print(" + opt + ")")
        if exc == "ValueError":
            hits.add(i)
    return hits


def infinite_loops(q):
    hits = set()
    for i, opt in enumerate(q["options"]):
        try:
            run(opt, timeout=1)
        except subprocess.TimeoutExpired:
            hits.add(i)
    return hits


def alias_truths(q):
    ns = {}
    exec(q["code"], ns)
    truths = [ns["x"][0] == 9, ns["x"] is not ns["y"],
              ns["y"] is ns["x"], ns["x"] == [1, 2, 3]]
    return {i for i, t in enumerate(truths) if t}


def valid_calls(q):
    hits = set()
    for i, opt in enumerate(q["options"]):
        _, exc, _ = run(q["code"] + "\nprint(" + opt + ")")
        if exc is None:
            hits.add(i)
    return hits


# ----------------------------------------------------------------- EXAM A
EXAM_A = [
    # ---- Block 1
    Q(1, "What is the output of the following code?",
      ["x-y!z", "x-y! z", "x y z", "x-y-z"], 0,
      "`sep` goes between the items of one print. `end` replaces the newline after the first print. "
      "So the second print continues on the same line.",
      code='print("x", "y", sep="-", end="!")\nprint("z")', expect="out"),
    Q(1, "What is the output if the user enters two lines containing `ab` and `3` respectively?",
      ["ababab", "ab3", "3ab", "TypeError"], 0,
      "`a` holds the string ab. `int(input())` turns the text 3 into the number 3. "
      "A string times an integer repeats the string.",
      code='a = input()\nb = int(input())\nprint(a * b)', stdin=["ab", "3"], expect="out"),
    Q(1, "Which of the following variable names are illegal? (Select two answers)",
      ["my-var", "_total", "2nd_place", "Score"], [0, 2],
      "A name cannot contain a hyphen. A name cannot start with a digit. "
      "`_total` and `Score` are legal, and names are case-sensitive.",
      multi=True, check=lambda q: illegal_names(q["options"])),
    Q(1, "What is the output of the following code?",
      ["3 2 8", "3.4 2 8", "3 3 8", "3 2 6"], 0,
      "`//` gives the whole-number quotient, so 17 // 5 is 3. `%` gives the remainder, 2. "
      "`**` raises to a power, so 2 ** 3 is 8.",
      code="print(17 // 5, 17 % 5, 2 ** 3)", expect="out"),
    Q(1, "What is the output of the following code?",
      ["True", "False", "5", "SyntaxError"], 0,
      "`and` binds tighter than `or`. First, `x > 3 and y < 5` is True and False, which is False. "
      "Then False or `x == 5` is False or True, which is True.",
      code="x = 5\ny = 8\nprint(x > 3 and y < 5 or x == 5)", expect="out"),
    Q(1, "What is the output of the following code?",
      ["8 14 6", "8 6 14", "14 8 6", "12 10 2"], 0,
      "12 is 1100 and 10 is 1010 in binary. AND keeps columns where both bits are 1: 1000, which is 8. "
      "OR keeps columns where either bit is 1: 1110, which is 14. XOR keeps columns that differ: 0110, which is 6.",
      code="print(12 & 10, 12 | 10, 12 ^ 10)", expect="out"),
    # ---- Block 2
    Q(2, "What is the output of the following code?",
      ["done 0", "done 3", "done 1", "Nothing is printed"], 0,
      "The `while` test runs before each pass, so n goes 3, 2, 1, 0. "
      "The loop ends without a `break`, so the `else` block runs and prints done 0.",
      code='n = 3\nwhile n > 0:\n    n -= 1\nelse:\n    print("done", n)', expect="out"),
    Q(2, "What is the output of the following code?",
      ["3", "no break 3", "no break 4", "4"], 0,
      "At i = 3 the `break` fires. The `else` of a loop is skipped after a `break`. "
      "The variable i keeps its last value, 3.",
      code='for i in range(5):\n    if i == 3:\n        break\nelse:\n    print("no break")\nprint(i)',
      expect="out"),
    Q(2, "What is the output of the following code?",
      ["9", "6", "15", "12"], 0,
      "`continue` skips the addition for even values of i. Only 1, 3 and 5 are added. "
      "The total is 9.",
      code="total = 0\nfor i in range(6):\n    if i % 2 == 0:\n        continue\n    total += i\nprint(total)",
      expect="out"),
    Q(2, "What is the output of the following code?",
      ["[10, 7, 4, 1]", "[10, 7, 4, 1, 0]", "[7, 4, 1]", "[10, 7, 4]"], 0,
      "The step is -3, so the values are 10, 7, 4, 1. The next value, -2, is already past the stop value 0. "
      "The stop value itself is never included.",
      code="print(list(range(10, 0, -3)))", expect="out"),
    Q(2, "How many stars does the following code send to the console?",
      ["zero", "two", "three", "six"], 2,
      "For i = 0, `range(0)` is empty. For i = 1 the inner loop runs once, and for i = 2 it runs twice. "
      "That is 0 + 1 + 2 = 3 stars.",
      code='for i in range(3):\n    for j in range(i):\n        print("*", end="")',
      expect=lambda out: NUM_WORD[len(out)]),
    Q(2, "What is the output of the following code?",
      ["both", "three", "five", "none"], 2,
      "20 is not divisible by 3, so the first two tests fail. `20 % 5 == 0` is true, so five prints. "
      "Only the first true branch runs.",
      code='x = 20\nif x % 3 == 0 and x % 5 == 0:\n    print("both")\nelif x % 3 == 0:\n    print("three")\n'
           'elif x % 5 == 0:\n    print("five")\nelse:\n    print("none")', expect="out"),
    Q(2, "How many stars does the following code send to the console?",
      ["zero", "one", "two", "three"], 0,
      "The default step is +1. Counting up from 2 can never reach -1. "
      "So the range is empty and the loop body never runs.",
      code='for i in range(2, -1):\n    print("*", end="")',
      expect=lambda out: NUM_WORD[len(out)]),
    Q(2, "What is the output of the following code?",
      ["32", "16", "20", "40"], 0,
      "i doubles each pass: 1, 2, 4, 8, 16, 32. At 16 the test 16 < 20 is true, so i becomes 32. "
      "At 32 the test fails, and 32 is printed.",
      code="i = 1\nwhile i < 20:\n    i *= 2\nprint(i)", expect="out"),
    Q(2, "What does the `continue` statement do inside a loop?",
      ["It skips the rest of the current pass and starts the next pass",
       "It leaves the loop completely",
       "It restarts the whole loop from the first value",
       "It does nothing and only marks the loop"], 0,
      "`continue` ends only the current pass. The loop then moves on to the next value. "
      "`break` is the statement that leaves the loop.", prose=True),
    Q(2, "What is the output of the following code?",
      ["ABC", "abc", "A B C", "aBC"], 0,
      "`upper()` turns each letter into a capital. `end=\"\"` stops the newline after each print. "
      "The letters join as ABC.",
      code='for ch in "abc":\n    print(ch.upper(), end="")', expect="out"),
    # ---- Block 3
    Q(3, "What is the output of the following code?",
      ["[20, 30, 40]", "[20, 30, 40, 50]", "[10, 20, 30, 40]", "[20, 30]"], 0,
      "Index 1 holds 20, so the slice starts there. The stop -1 means up to, but not including, the last item. "
      "That leaves 20, 30 and 40.",
      code="nums = [10, 20, 30, 40, 50]\nprint(nums[1:-1])", expect="out"),
    Q(3, "What is the output of the following code?",
      ["[4, 3, 2, 1]", "[1, 2, 3, 4]", "[4, 2, 1, 3]", "[3, 1, 2, 4]"], 0,
      "Append gives [3, 1, 2, 4]. Sort gives [1, 2, 3, 4]. Reverse gives [4, 3, 2, 1].",
      code="lst = [3, 1, 2]\nlst.append(4)\nlst.sort()\nlst.reverse()\nprint(lst)", expect="out"),
    Q(3, "What is the output of the following code?",
      ["[1, 2, 3] [1, 2, 3, 4]", "[1, 2] [1, 2, 3, 4]", "[1, 2, 3, 4] [1, 2, 3, 4]", "[1, 2, 3] [1, 2, 4]"], 0,
      "`b = a` gives the same list a second name, so `b.append(3)` changes a. "
      "The slice `a[:]` makes a copy. The 4 goes only into c.",
      code="a = [1, 2]\nb = a\nb.append(3)\nc = a[:]\nc.append(4)\nprint(a, c)", expect="out"),
    Q(3, "Which snippet raises a TypeError because tuples are immutable?",
      ["t = (1, 2)\nt[0] = 5", "t = (1, 2)\nprint(t[0])", "t = (1, 2)\nprint(t + (3,))", "t = (1, 2)\nprint(len(t))"], 0,
      "Tuples cannot change after they are created. Assigning to `t[0]` raises TypeError. "
      "The other snippets only read the tuple or build a new one.",
      check=raises_in_option("TypeError")),
    Q(3, "What is the output of the following code?",
      ["3 True", "2 True", "3 False", "3 b"], 0,
      "Adding the key c gives 3 entries. The `in` operator checks keys, and b is a key. "
      "So the output is 3 True.",
      code='d = {"a": 1, "b": 2}\nd["c"] = 3\nprint(len(d), "b" in d)', expect="out"),
    Q(3, "What is the output of the following code?",
      ["7", "xy", "25", "2"], 0,
      "`values()` gives 2 and then 5. The loop adds them to the total, which is 7.",
      code='d = {"x": 2, "y": 5}\ntotal = 0\nfor v in d.values():\n    total += v\nprint(total)', expect="out"),
    Q(3, "What happens when the following code runs?",
      ["KeyError", "IndexError", "ValueError", "None is printed"], 0,
      "Square brackets on a dictionary with a missing key raise KeyError. "
      "IndexError is for missing positions in lists and tuples.",
      code='d = {"k": 1}\nprint(d["z"])', expect="exc"),
    Q(3, "What is the output of the following code?",
      ["[2, 6]", "[0, 4]", "[1, 3]", "[2, 4, 6]"], 0,
      "Only n = 1 and n = 3 pass the `if` test. Each is doubled. The result is [2, 6].",
      code="print([n * 2 for n in range(4) if n % 2 == 1])", expect="out"),
    Q(3, "What is the output of the following code?",
      ["[9, 2, 3]", "[1, 9, 2, 3]", "[2, 9, 3]", "[9, 1, 2, 3]"], 0,
      "Inserting 9 at position 1 gives [1, 9, 2, 3]. Then `del lst[0]` removes the 1. "
      "The result is [9, 2, 3].",
      code="lst = [1, 2, 3]\nlst.insert(1, 9)\ndel lst[0]\nprint(lst)", expect="out"),
    # ---- Block 4
    Q(4, "What is the output of the following code?",
      ["9 32", "9 25", "6 10", "TypeError"], 0,
      "The first call uses the default exp = 2, so 3 ** 2 is 9. The second call passes 5, so 2 ** 5 is 32.",
      code="def power(base, exp=2):\n    return base ** exp\n\nprint(power(3), power(2, 5))", expect="out"),
    Q(4, "What is the output of the following code?",
      ["6", "10", "11", "TypeError"], 0,
      "`a` is 1, `b` keeps its default 1, and `c` is 5. Multiplication goes first: 1 * 5 is 5. "
      "Then 1 + 5 is 6.",
      code="def f(a, b=1, c=2):\n    return a + b * c\n\nprint(f(1, c=5))", expect="out"),
    Q(4, "What is the output of the following code?",
      ["None", "4", "0", "NameError"], 0,
      "The function has no `return` statement, so it gives back None. "
      "The variable x lives only inside the function.",
      code="def calc():\n    x = 4\n\nprint(calc())", expect="out"),
    Q(4, "What is the output of the following code?",
      ["10", "5", "15", "NameError"], 0,
      "The line `x = 5` inside the function creates a new local variable. "
      "The global x is never touched, so it stays 10.",
      code="x = 10\n\ndef change():\n    x = 5\n\nchange()\nprint(x)", expect="out"),
    Q(4, "What is the output of the following code?",
      ["24", "10", "4", "16"], 0,
      "f(4) = 4 * f(3), f(3) = 3 * f(2), f(2) = 2 * f(1), and f(1) returns 1. "
      "Going back up the values are 1, 2, 6 and 24.",
      code="def f(n):\n    if n <= 1:\n        return 1\n    return n * f(n - 1)\n\nprint(f(4))", expect="out"),
    Q(4, "What happens when the following code runs?",
      ["SyntaxError", "TypeError", "4", "-4"], 0,
      "A positional argument cannot follow a keyword argument. Python rejects the line before running anything. "
      "That makes it a SyntaxError.",
      code="def f(a, b):\n    return a - b\n\nprint(f(b=1, 5))", expect="exc"),
    Q(4, "What is the output of the following code?",
      ["V", "E", "V E", "ValueError"], 0,
      "`int(\"x\")` raises ValueError. The first matching `except` block runs and prints V. "
      "Python skips the remaining blocks.",
      code='try:\n    print(int("x"))\nexcept ValueError:\n    print("V")\nexcept Exception:\n    print("E")',
      expect="out"),
    Q(4, "What is the output of the following code?",
      ["caught", "ZeroDivisionError", "Nothing is printed", "None"], 0,
      "The error starts inside `b` and travels back to the caller. "
      "The `try` block around `a()` catches it, so caught is printed.",
      code='def a():\n    return b()\n\ndef b():\n    return 1 / 0\n\ntry:\n    a()\nexcept ZeroDivisionError:\n    print("caught")',
      expect="out"),
    Q(4, "Which expression raises a ValueError?",
      ["int(\"4.5\")", "int(4.5)", "float(\"4.5\")", "str(4.5)"], 0,
      "`int(\"4.5\")` fails because the text is not a whole-number string. "
      "The other three are valid conversions.",
      check=value_error_exprs),
    Q(4, "What is the output of the following code?",
      ["7 12", "(7, 12)", "12 7", "TypeError"], 0,
      "The function returns the tuple (7, 12). Tuple unpacking puts 7 into `s` and 12 into `p`.",
      code="def mm(a, b):\n    return a + b, a * b\n\ns, p = mm(3, 4)\nprint(s, p)", expect="out"),
]

# ----------------------------------------------------------------- EXAM B
EXAM_B = [
    # ---- Block 1
    Q(1, "What is the output of the following code?",
      ["one-two", "one - two", "one two", "one-"], 0,
      "`end=\"-\"` replaces the newline after one. The next print starts right after the dash. "
      "The output is one-two.",
      code='print("one", end="-")\nprint("two")', expect="out"),
    Q(1, "What is the output if the user enters two lines containing `9` and `2` respectively?",
      ["4 1", "4.5 1", "4 0", "4.5 0.5"], 0,
      "`//` gives the whole-number quotient: 9 // 2 is 4. `%` gives the remainder, which is 1.",
      code="a = int(input())\nb = int(input())\nprint(a // b, a % b)", stdin=["9", "2"], expect="out"),
    Q(1, "Which of the following variable names are illegal? (Select two answers)",
      ["class", "Class", "lambda", "_lambda"], [0, 2],
      "`class` and `lambda` are reserved keywords. `Class` differs by one capital letter, so it is legal. "
      "`_lambda` is a normal name.",
      multi=True, check=lambda q: illegal_names(q["options"])),
    Q(1, "What is the output of the following code?",
      ["8", "6", "10", "20"], 0,
      "`**` goes first: 4 ** 2 is 16. Then `*` and `//` go left to right: 3 * 16 is 48, and 48 // 8 is 6. "
      "Finally 2 + 6 is 8.",
      code="print(2 + 3 * 4 ** 2 // 8)", expect="out"),
    Q(1, "What is the output of the following code?",
      ["True", "False", "None", "SyntaxError"], 0,
      "`4 < 2` is False, so `not` turns it into True. In the brackets, `5 != 5` is False and `3 >= 3` is True. "
      "So the `or` gives True, and True and True is True.",
      code="print(not (4 < 2) and (5 != 5 or 3 >= 3))", expect="out"),
    Q(1, "What is the output of the following code?",
      ["3", "3.75", "4", "15"], 0,
      "The steps are 7 - 2 = 5, then 5 * 3 = 15, then 15 // 4 = 3. "
      "Floor division keeps only the whole part.",
      code="x = 7\nx -= 2\nx *= 3\nx //= 4\nprint(x)", expect="out"),
    # ---- Block 2
    Q(2, "What is the output of the following code?",
      ["4", "else 4", "6", "else 6"], 0,
      "k goes 2, then 4. At 4 the `break` fires, so the `else` block is skipped. "
      "The final print shows 4.",
      code='k = 0\nwhile k < 5:\n    k += 2\n    if k == 4:\n        break\nelse:\n    print("else")\nprint(k)',
      expect="out"),
    Q(2, "What is the output of the following code?",
      ["end 2", "end 3", "end 0", "Nothing is printed"], 0,
      "The loop finishes without a `break`, so the `else` block runs. "
      "After the loop, i still holds its last value, 2.",
      code='for i in range(3):\n    pass\nelse:\n    print("end", i)', expect="out"),
    Q(2, "What is the output of the following code?",
      ["19", "28", "12", "16"], 0,
      "The values 3 and 6 are skipped by `continue`. The total is 1 + 2 + 4 + 5 + 7, which is 19.",
      code="total = 0\nfor i in range(1, 8):\n    if i % 3 == 0:\n        continue\n    total += i\nprint(total)",
      expect="out"),
    Q(2, "What is the output of the following code?",
      ["[-2, -1, 0, 1, 2]", "[-2, -1, 0, 1, 2, 3]", "[-1, 0, 1, 2]", "[]"], 0,
      "The range starts at -2 and stops before 3. So the list holds -2 up to 2.",
      code="print(list(range(-2, 3)))", expect="out"),
    Q(2, "How many x characters does the following code send to the console?",
      ["four", "six", "ten", "sixteen"], 1,
      "Count the pairs where a is less than b. They are (0,1) (0,2) (0,3) (1,2) (1,3) and (2,3). "
      "That makes six.",
      code='for a in range(4):\n    for b in range(4):\n        if a < b:\n            print("x", end="")',
      expect=lambda out: NUM_WORD[len(out)] if len(out) in NUM_WORD else "sixteen"),
    Q(2, "What is the output of the following code?",
      ["A B", "A", "A B C", "B"], 0,
      "The two `if` statements are separate. The first prints A. "
      "The second test is true, so B prints and its `else` is skipped.",
      code='n = 7\nif n > 5:\n    print("A", end=" ")\nif n > 3:\n    print("B", end=" ")\nelse:\n    print("C", end=" ")',
      expect="out"),
    Q(2, "How many stars does the following code send to the console?",
      ["zero", "two", "three", "five"], 0,
      "The step is +2, so counting up from 5 can never reach 0. "
      "The range is empty and the loop body never runs.",
      code='for i in range(5, 0, 2):\n    print("*", end="")',
      expect=lambda out: NUM_WORD[len(out)]),
    Q(2, "What is the output of the following code?",
      ["4", "7", "1", "10"], 0,
      "n goes 10, 7, 4. At 4 the test 4 > 4 fails and the loop ends. "
      "The print sits after the loop, so it shows 4 once.",
      code="n = 10\nwhile n > 4:\n    n -= 3\nprint(n)", expect="out"),
    Q(2, "What is the output of the following code?",
      ["123", "012", "0123", "321"], 0,
      "The print is inside the loop. x becomes 1, 2 and 3, and each value is printed on the same line.",
      code='x = 0\nwhile x < 3:\n    x += 1\n    print(x, end="")', expect="out"),
    Q(2, "Which of the following loops runs forever?",
      ["i = 0\nwhile i < 3:\n    i += 1",
       "i = 5\nwhile i > 0:\n    i += 1",
       "for i in range(3):\n    pass",
       "i = 0\nwhile i != 3:\n    i += 1"], 1,
      "In the second loop, i starts at 5 and only grows. The test `i > 0` stays true forever. "
      "The other loops all reach their end.",
      check=infinite_loops),
    # ---- Block 3
    Q(3, "What is the output of the following code?",
      ["[5, 6, 7]", "[5, 6, 7, 8]", "[7, 8, 9]", "[6, 7, 8]"], 0,
      "A stop of -2 chops the last two items. That leaves 5, 6 and 7.",
      code="s = [5, 6, 7, 8, 9]\nprint(s[:-2])", expect="out"),
    Q(3, "What is the output of the following code?",
      ["[1, 2, 4]", "[1, 2, 9]", "[4, 2, 1]", "[1, 2, 4, 9]"], 0,
      "`pop()` removes the last item, 9. Append 1 gives [4, 2, 1]. Sort gives [1, 2, 4].",
      code="lst = [4, 2, 9]\nlst.pop()\nlst.append(1)\nlst.sort()\nprint(lst)", expect="out"),
    Q(3, "Which of the following sentences are true about the code? (Select two answers)",
      ["x[0] is now 9", "x and y are different lists", "y refers to the same list as x", "x is still [1, 2, 3]"], [0, 2],
      "`y = x` gives one list a second name. Changing `y[0]` changes that one shared list. "
      "So x[0] is also 9.",
      code="x = [1, 2, 3]\ny = x\ny[0] = 9", multi=True, check=alias_truths, prose=True),
    Q(3, "What is the output of the following code?",
      ["(8, 15) 2 1", "[8, 15] 2 1", "(8, 15) 15 1", "(4, 8) 2 1"], 0,
      "The slice `t[1:]` starts at index 1 and gives (8, 15). `index(15)` returns the position, 2. "
      "`count(4)` returns 1.",
      code="t = (4, 8, 15)\nprint(t[1:], t.index(15), t.count(4))", expect="out"),
    Q(3, "What is the output of the following code?",
      ["{'b': 2}", "{'a': 1, 'b': 2}", "{'a': 1}", "{}"], 0,
      "`update` adds the key b. `pop(\"a\")` removes the key a. Only {'b': 2} is left.",
      code='d = {"a": 1}\nd.update({"b": 2})\nd.pop("a")\nprint(d)', expect="out"),
    Q(3, "What is the output of the following code?",
      ["pq", "31", "qp", "('p', 'q')"], 0,
      "Looping over a dictionary gives its keys, in the order they were added. The keys are p and q.",
      code='d = {"p": 3, "q": 1}\nfor k in d:\n    print(k, end="")', expect="out"),
    Q(3, "What happens when the following code runs?",
      ["IndexError", "KeyError", "ValueError", "None is printed"], 0,
      "Square brackets on a list with a missing position raise IndexError. "
      "The list has only positions 0 and 1.",
      code="lst = [1, 2]\nprint(lst[5])", expect="exc"),
    Q(3, "What is the output of the following code?",
      ["5", "4", "7", "3"], 0,
      "`m[1][0]` is 3. `m[0][1]` is 2. The sum is 5.",
      code="m = [[1, 2], [3, 4]]\nprint(m[1][0] + m[0][1])", expect="out"),
    Q(3, "What is the output of the following code?",
      ["6", "10", "4", "0"], 0,
      "The comprehension keeps 0, 2 and 4. Their sum is 6.",
      code="print(sum([i for i in range(5) if i % 2 == 0]))", expect="out"),
    # ---- Block 4
    Q(4, "What is the output of the following code?",
      ["Al! Bo?", "Al Bo", "Al!? Bo?", "TypeError"], 0,
      "The first call uses the default \"!\". The second call passes \"?\". "
      "The two results are joined by a space.",
      code='def greet(name, punct="!"):\n    return name + punct\n\nprint(greet("Al"), greet("Bo", "?"))',
      expect="out"),
    Q(4, "What is the output of the following code?",
      ["5", "7", "8", "TypeError"], 0,
      "`a` is 2, `b` keeps its default 2, and `c` is 1. So 2 * 2 + 1 is 5.",
      code="def f(a, b=2, c=3):\n    return a * b + c\n\nprint(f(2, c=1))", expect="out"),
    Q(4, "What is the output of the following code?",
      ["9 None", "9 9", "None", "9"], 0,
      "`sq(3)` prints 9. It has no `return`, so `v` is None. The second print shows None.",
      code="def sq(x):\n    print(x * x)\n\nv = sq(3)\nprint(v)", expect="out"),
    Q(4, "What is the output of the following code?",
      ["2", "0", "1", "UnboundLocalError"], 0,
      "`global count` lets the function change the outer variable. Two calls raise it from 0 to 2.",
      code="count = 0\n\ndef inc():\n    global count\n    count += 1\n\ninc()\ninc()\nprint(count)",
      expect="out"),
    Q(4, "What is the output of the following code?",
      ["8", "13", "6", "5"], 0,
      "This function follows the Fibonacci pattern: 0, 1, 1, 2, 3, 5, 8. So f(6) is 8.",
      code="def f(n):\n    if n < 2:\n        return n\n    return f(n - 1) + f(n - 2)\n\nprint(f(6))",
      expect="out"),
    Q(4, "What happens when the following code runs?",
      ["TypeError", "ValueError", "1", "NameError"], 0,
      "The function needs two arguments. Passing only one raises TypeError, because the value for `b` is missing.",
      code="def f(a, b):\n    return a + b\n\nprint(f(1))", expect="exc"),
    Q(4, "What is the output of the following code?",
      ["I", "V", "V I", "The program crashes with IndexError"], 0,
      "The error is IndexError. The first `except` expects ValueError, so it is skipped. "
      "The second one matches and prints I.",
      code='try:\n    x = [1][3]\nexcept ValueError:\n    print("V")\nexcept IndexError:\n    print("I")',
      expect="out"),
    Q(4, "What is the output of the following code?",
      ["5 x 2", "5 2", "5", "ZeroDivisionError"], 0,
      "10 // 2 gives 5, which prints. d = 0 raises ZeroDivisionError, so x prints. "
      "Then 10 // 5 gives 2.",
      code='for d in [2, 0, 5]:\n    try:\n        print(10 // d, end=" ")\n    except ZeroDivisionError:\n        print("x", end=" ")',
      expect="out"),
    Q(4, "Which of the following calls are valid? (Select two answers)",
      ["f()", "f(1)", "f(y=2, x=3)", "f(1, 2, 3)"], [1, 2],
      "`x` has no default, so it is required. `f(1)` and `f(y=2, x=3)` both supply it. "
      "`f()` is missing x, and `f(1, 2, 3)` has too many arguments.",
      code="def f(x, y=0):\n    return x + y", multi=True, check=valid_calls),
    Q(4, "What is the output of the following code?",
      ["[0, 1]", "[0]", "[1]", "None"], 0,
      "A list passed to a function is not copied. The function changes the same list object. "
      "So `data` becomes [0, 1].",
      code="def f(lst):\n    lst.append(1)\n\ndata = [0]\nf(data)\nprint(data)", expect="out"),
]

EXAMS = [("A", "Exam A", EXAM_A), ("B", "Exam B", EXAM_B)]


# ----------------------------------------------------------- verification
def verify(exam_id, idx, q):
    label = f"Exam {exam_id} Q{idx}"
    n = len(q["options"])
    assert n >= 3, f"{label}: needs at least 3 options"
    assert len(set(q["options"])) == n, f"{label}: duplicate options"
    assert all(0 <= a < n for a in q["answer"]), f"{label}: answer index out of range"
    assert q["multi"] == (len(q["answer"]) > 1), f"{label}: multi flag mismatch"
    if q["check"]:
        truth = q["check"](q)
        assert truth == set(q["answer"]), f"{label}: check says {sorted(truth)}, key says {q['answer']}"
        return
    if q["expect"] is None:
        # Conceptual question with no code: nothing to run.
        assert q["code"] is None, f"{label}: code question needs a verification"
        return
    out, exc, raw = run(q["code"], q["stdin"])
    correct = q["options"][q["answer"][0]]
    if q["expect"] == "out":
        assert exc is None, f"{label}: unexpected {exc}"
        assert out == " ".join(correct.split()), f"{label}: ran {out!r}, key {correct!r}"
    elif q["expect"] == "exc":
        assert exc is not None, f"{label}: expected an exception"
        assert exc in correct, f"{label}: raised {exc}, key {correct!r}"
    else:
        assert exc is None, f"{label}: unexpected {exc}"
        assert q["expect"](raw) == correct, f"{label}: computed {q['expect'](raw)!r}, key {correct!r}"


# A different salt for Exams D, E and H gives a more even spread of answer letters.
SHUFFLE_SALT = {"D": "-e", "E": "-c", "H": "-c"}


def shuffle_options(exam_id, n, q):
    """Shuffle options with a fixed seed so builds are repeatable.

    Number-word options (zero, one, two...) keep their natural order.
    """
    q = dict(q)
    if all(opt in NUM_WORD.values() or opt == "sixteen" for opt in q["options"]):
        return q
    import random
    rng = random.Random(f"pcep-{exam_id}-{n}{SHUFFLE_SALT.get(exam_id, '')}")
    order = list(range(len(q["options"])))
    rng.shuffle(order)
    q["options"] = [q["options"][i] for i in order]
    q["answer"] = sorted(order.index(a) for a in q["answer"])
    return q


def sentence_check(label, text):
    plain = re.sub(r"`[^`]*`", "X", text)
    for sentence in re.split(r"(?<=[.!?])\s+", plain.strip()):
        words = len(sentence.split())
        assert words <= 22, f"{label}: {words}-word sentence: {sentence[:60]}..."


def build():
    from more_exams import EXAM_C, EXAM_D
    from exams_e_f import EXAM_E, EXAM_F
    from exams_g_h import EXAM_G, EXAM_H
    all_exams = EXAMS + [("C", "Exam C", EXAM_C), ("D", "Exam D", EXAM_D),
                         ("E", "Exam E", EXAM_E), ("F", "Exam F", EXAM_F),
                         ("G", "Exam G", EXAM_G), ("H", "Exam H", EXAM_H)]
    exams_out = []
    for exam_id, title, questions in all_exams:
        counts = {}
        for i, q in enumerate(questions, 1):
            verify(exam_id, i, q)
            sentence_check(f"Exam {exam_id} Q{i} why", q["why"])
            sentence_check(f"Exam {exam_id} Q{i} text", q["text"])
            counts[q["block"]] = counts.get(q["block"], 0) + 1
        assert len(questions) == 35, f"{title}: expected 35 questions"
        shuffled = [shuffle_options(exam_id, i, q) for i, q in enumerate(questions, 1)]
        spread = [0, 0, 0, 0, 0]
        for q in shuffled:
            for a in q["answer"]:
                spread[a] += 1
        print(f"{title}: correct-answer position counts A-E = {spread}")
        exams_out.append({
            "id": exam_id,
            "title": title,
            "blockCounts": {str(k): v for k, v in sorted(counts.items())},
            "questions": [{
                "n": i, "block": q["block"], "type": "multi" if q["multi"] else "single",
                "text": q["text"], "code": q["code"], "options": q["options"],
                "optionStyle": "text" if q["prose"] else "code",
                "answer": q["answer"], "why": q["why"],
            } for i, q in enumerate(shuffled, 1)],
        })
    data = {
        "meta": {"passPercent": 70, "minutes": 45,
                 "blocks": {str(k): v for k, v in BLOCKS.items()}},
        "exams": exams_out,
    }
    header = ("/* PCEP Practice Exams - question data.\n"
              "   Hoodtronics LLC — Indianapolis, IN\n"
              "   Generated by scripts/build_exams.py. Do not edit by hand. */\n")
    (ROOT / "js" / "exams-data.js").write_text(
        header + "window.PCEP_DATA = " + json.dumps(data, indent=1, ensure_ascii=False) + ";\n",
        encoding="utf-8")
    for exam in exams_out:
        write_answer_key(exam)
    print("OK: verified", sum(len(e["questions"]) for e in exams_out), "questions")


def write_answer_key(exam):
    lines = [f"# {exam['title']} - Answer Key and Solutions", "",
             "Hoodtronics LLC — Indianapolis, IN", "",
             "Pass mark: 70 percent. Multi-select questions are scored all-or-nothing.", "",
             "Study more with the Python Institute's courses and practice tests on Edube: https://edube.org/", "",
             "## Quick key", "", "| Q | Answer |", "|---|---|"]
    for q in exam["questions"]:
        letters = ", ".join("ABCDE"[a] for a in q["answer"])
        lines.append(f"| {q['n']} | {letters} |")
    lines += ["", "## Solutions", ""]
    for q in exam["questions"]:
        lines.append(f"### Question {q['n']} (Block {q['block']})")
        lines.append("")
        lines.append(q["text"])
        lines.append("")
        if q["code"]:
            lines += ["```python", q["code"], "```", ""]
        for i, opt in enumerate(q["options"]):
            mark = " **(correct)**" if i in q["answer"] else ""
            if "\n" in opt:
                lines.append(f"- {'ABCDE'[i]}.{mark}")
                lines += ["", "  ```python"] + ["  " + ln for ln in opt.split("\n")] + ["  ```"]
            else:
                lines.append(f"- {'ABCDE'[i]}. `{opt}`{mark}")
        lines += ["", f"**Solution:** {q['why']}", ""]
    out = ROOT / "docs" / f"answer-key-exam-{exam['id'].lower()}.md"
    out.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    build()
