# ============================================================
# PYTHON COMPLETE MASTER NOTES (01 - 90)
# Beginner -> Advanced | Single runnable reference file
# ============================================================
# Use:
# 1) Save as Python_Complete_Notes.py
# 2) Run: python Python_Complete_Notes.py
# 3) Uncomment one demo_* call inside main() to explore.
# Notes are compact reference explanations + runnable demonstrations.
# Based on Python language and standard-library documentation.
# ============================================================

# 01. PYTHON INTRODUCTION
# Python is a readable, general-purpose language used for automation,
# web development, data analysis, AI, scripting, and more.
# .py files contain source code. Run: python filename.py
# Indentation defines blocks. # begins a line comment.
# Triple-quoted strings are strings, commonly used as docstrings.
def demo_01():
    print("Hello, Python!")
    print("Line 1\nLine 2")
    print("Tab:\tvalue")
    print(__name__)  # "__main__" when run directly


# 02. VARIABLES
# Variables are names bound to objects; type is inferred dynamically.
# Naming: letters/underscore first; then letters, digits, underscore.
# Convention: snake_case. Names are case-sensitive.
# Multiple assignment, unpacking, and deletion are supported.
def demo_02():
    age, name = 20, "Imran"
    x = y = 5
    a, b = 10, 20
    a, b = b, a  # swap
    print(age, name, x, y, a, b)
    del x  # name x is deleted


# 03. DATA TYPES
# Core types: int, float, complex, bool, str, list, tuple, range,
# dict, set, frozenset, bytes, bytearray, memoryview, NoneType.
# type(obj) shows type; isinstance(obj, type) checks membership.
def demo_03():
    values = [42, 3.14, 2+3j, True, "text", [1], (1,), range(3),
              {"a": 1}, {1, 2}, frozenset({1, 2}), b"abc",
              bytearray(b"abc"), memoryview(b"abc"), None]
    for v in values:
        print(repr(v), type(v))
    print(isinstance(True, int))  # True: bool is subclass of int


# 04. TYPE CASTING
# Explicit conversions: int(), float(), complex(), str(), bool(),
# list(), tuple(), set(), frozenset(), dict(), bytes().
# Conversions may fail (ValueError/TypeError); int(float) truncates.
# Truthiness: 0, None, False and empty containers are false.
def demo_04():
    print(int("12"), float("2.5"), str(10), bool([]), bool("x"))
    print(list("cat"), tuple([1, 2]), set([1, 1, 2]))
    print(int(3.9))  # truncates toward zero
    # int("3.9") raises ValueError; int(float("3.9")) -> 3


# 05. INPUT & OUTPUT
# input(prompt) reads text and returns str. Convert as needed.
# print(*objects, sep=" ", end="\n", file=..., flush=False)
# f-strings format expressions; format specifiers control display.
def demo_05():
    print("A", "B", sep=" | ", end="!\n")
    name, score = "Imran", 92.456
    print(f"{name}: {score:.2f}")
    print("Binary:", format(10, "b"), "Hex:", format(255, "x"))
    # age = int(input("Age: "))


# 06. OPERATORS
# Arithmetic: + - * / // % **; assignment: = += -= *= /= //= %= **= etc.
# Comparison: == != < <= > >=; logical: and or not.
# Bitwise: & | ^ ~ << >>. Membership: in/not in.
# Identity: is/is not (identity, not value equality).
def demo_06():
    a, b = 10, 3
    print(a+b, a-b, a*b, a/b, a//b, a%b, a**b)
    print(a == b, a != b, a > b, a <= b)
    print(True and False, True or False, not True)
    print(5 & 3, 5 | 3, 5 ^ 3, ~5, 5 << 1, 5 >> 1)
    print("py" in "python", 3 not in [1, 2])
    x = [1,  2]; y = x; z = [1, 2]
    print(x == z, x is y, x is z)


# 07. OPERATOR PRECEDENCE
# Parentheses clarify expressions. Arithmetic, shifts, bitwise,
# comparisons, not, and, or follow precedence rules.
# ** is right-associative; use parentheses for clarity.
def demo_07():
    print(2 + 3 * 4)       # 14
    print((2 + 3) * 4)     # 20
    print(2 ** 3 ** 2)     # 512
    print(-3 ** 2, (-3) ** 2)  # -9, 9


# 08. CONDITIONALS
# if / elif / else. Indentation defines each block.
# Conditional expression: value_if_true if condition else value_if_false.
# match/case (Python 3.10+) supports structural pattern matching.
def demo_08():
    n = 72
    if n >= 80:
        grade = "A"
    elif n >= 60:
        grade = "B"
    else:
        grade = "Needs practice"
    print(grade, "Pass" if n >= 40 else "Fail")
    # Python 3.10+
    match n // 10:
        case 8 | 9 | 10: print("Excellent")
        case 6 | 7: print("Good")
        case _: print("Other")


# 09. LOOPS
# for iterates over an iterable; while repeats while condition is true.
# range(stop), range(start, stop[, step]); stop is exclusive.
# Loop else runs if loop completes without break.
def demo_09():
    for i in range(1, 6):
        print(i, end=" ")
    print()
    for item in "Python":
        print(item, end=" ")
    print()
    i = 1
    while i <= 3:
        print(i)
        i += 1
    for x in range(3):
        print(x)
    else:
        print("Loop completed without break")


# 10. LOOP CONTROL
# break exits loop; continue skips to next iteration; pass is a placeholder.
def demo_10():
    for n in range(6):
        if n == 2:
            continue
        if n == 5:
            break
        print(n)
    if True:
        pass  # placeholder for a future block


# 11. STRINGS
# str is immutable Unicode text. Indexing starts at 0; negative indexes
# count from end. Slicing: s[start:stop:step].
# Concatenate with +, repeat with *, membership with in.
def demo_11():
    s = "Python"
    print(s[0], s[-1], s[1:4], s[::-1])
    print("Py" + "thon", "ha" * 3, "th" in s)
    # s[0] = "J"  # TypeError: immutable


# 12. STRING METHODS
# Case: upper/lower/casefold/title/capitalize/swapcase.
# Trim: strip/lstrip/rstrip; replace; removeprefix/removesuffix (3.9+).
# Search: find/rfind/index/rindex/count; startswith/endswith.
# Split: split/rsplit/splitlines/partition/rpartition; join.
# Tests: isalpha/isalnum/isascii/isdecimal/isdigit/isnumeric/
# isidentifier/islower/isupper/istitle/isspace/isprintable.
# Format: format/format_map; align: center/ljust/rjust/zfill.
# Translation: maketrans/translate; encoding: encode.
def demo_12():
    s = "  Python programming  "
    print(s.strip().upper(), s.lower(), s.title(), s.capitalize())
    print("PyTHON".swapcase(), "Straße".casefold())
    print("banana".replace("a", "o"), "prefix".removeprefix("pre"))
    print("file.txt".removesuffix(".txt"))
    print("banana".find("na"), "banana".rfind("na"), "banana".count("a"))
    print("Python".startswith("Py"), "Python".endswith("on"))
    print("a,b,c".split(","), "a,b,c".rsplit(",", 1))
    print("one\ntwo".splitlines(), "a-b".partition("-"))
    print("-".join(["a", "b"]), "x".center(5, "-"))
    print("7".zfill(3), "hi".ljust(5, "."))
    print("abc".isalpha(), "123".isdigit(), "a_1".isidentifier())
    print("{name}".format(name="Python"), f"{3.14159:.2f}")
    table = str.maketrans("abc", "123")
    print("cab".translate(table), "abc".encode("utf-8"))


# 13. LISTS
# Ordered, mutable, duplicates allowed. [] or list(iterable).
# Indexing/slicing; nested lists; iteration; unpacking.
# Copy: copy(), list(), slicing (shallow copies).
def demo_13():
    a = [10, "x", 3.5]
    print(a[0], a[-1], a[1:])
    a[0] = 99
    matrix = [[1, 2], [3, 4]]
    print(matrix[1][0])
    first, *middle, last = [1, 2, 3, 4]
    print(first, middle, last, a)
    b = a.copy()
    print(b, list(reversed(a)))


# 14. LIST METHODS
# append(x), extend(iterable), insert(i,x), remove(x), pop([i]),
# clear(), index(x[,start[,end]]), count(x), sort(key=None,reverse=False),
# reverse(), copy(). Most modifying methods return None.
# sorted(iterable) creates new sorted list; reversed() returns iterator.
def demo_14():
    a = [3, 1, 2, 1]
    a.append(4); a.extend([5, 6]); a.insert(0, 0)
    print(a)
    a.remove(1); print(a.pop(), a)
    print(a.count(1), a.index(2))
    a.sort(); print(a)
    a.sort(reverse=True); print(a)
    a.reverse(); print(a)
    print(sorted(a), list(reversed(a)))
    b = a.copy(); b.clear(); print(b)


# 15. TUPLES
# Ordered, immutable, duplicates allowed. () or tuple(iterable).
# Single item requires comma: (5,). Packing/unpacking supported.
def demo_15():
    t = (1, "x", 3)
    single = (5,)
    packed = 1, 2, 3
    a, b, c = packed
    print(t, single, a, b, c, t[0], t[1:])
    # t[0] = 99  # TypeError


# 16. TUPLE METHODS
# Tuple has count(x) and index(x[,start[,end]]).
# Built-ins can be used: len, min, max, sum, sorted, any, all.
def demo_16():
    t = (1, 2, 2, 3)
    print(t.count(2), t.index(3), len(t), min(t), max(t), sum(t))
    print(sorted(t), any(t), all(t))


# 17. SETS
# Mutable unordered collection of unique hashable elements.
# {} creates dict; use set() for empty set.
# Operations: union |, intersection &, difference -, symmetric difference ^.
# Comparisons: subset <=/<, superset >=/>; membership is efficient.
def demo_17():
    a, b = {1, 2, 3}, {3, 4, 5}
    print(a | b, a & b, a - b, a ^ b)
    print(a <= b, a.isdisjoint({8, 9}))
    print(set([1, 1, 2]), 2 in a)


# 18. SET METHODS
# add, update, remove (KeyError if missing), discard (safe), pop,
# clear, copy; union, intersection, difference, symmetric_difference;
# intersection_update, difference_update, symmetric_difference_update;
# issubset, issuperset, isdisjoint.
def demo_18():
    s = {1, 2}; s.add(3); s.update([4, 5]); s.discard(2)
    print(s)
    s.remove(1); print(s.pop(), s)
    a, b = {1, 2, 3}, {3, 4}
    a.intersection_update(b); print(a)
    a, b = {1, 2, 3}, {3, 4}
    a.difference_update(b); print(a)
    a, b = {1, 2, 3}, {3, 4}
    a.symmetric_difference_update(b); print(a)
    print({1, 2}.issubset({1, 2, 3}), {1, 2, 3}.issuperset({1, 2}))


# 19. FROZENSET
# frozenset(iterable) is immutable and hashable if elements are hashable.
# It supports set algebra but not mutating methods.
def demo_19():
    a, b = frozenset([1, 2]), frozenset([2, 3])
    print(a | b, a & b, a - b, a ^ b)
    d = {a: "immutable set as key"}
    print(d[a])


# 20. DICTIONARIES
# Mutable mapping of unique hashable keys to values; insertion ordered
# (language guarantee from Python 3.7). Create with {}, dict().
# Access: d[key] (KeyError) or get(key,default).
# Membership tests keys. Iterate keys, values, items.
# Nested dictionaries; dictionary comprehensions.
def demo_20():
    d = {"name": "Imran", "age": 20}
    print(d["name"], d.get("missing"), d.get("missing", "N/A"))
    d["age"] = 21; d["dept"] = "SWE"
    print(d, list(d.keys()), list(d.values()), list(d.items()))
    print("name" in d, "Imran" in d)  # membership is key-based
    for k, v in d.items(): print(k, v)
    nested = {"student": {"name": "Imran", "age": 20}}
    print(nested["student"]["name"])
    squares = {n: n*n for n in range(5)}
    print(squares)


# 21. DICTIONARY METHODS
# get, keys, values, items, update, setdefault, pop, popitem, clear,
# copy, fromkeys. d | other and d |= other (3.9+).
def demo_21():
    d = {"a": 1, "b": 2}
    print(d.get("a"), d.setdefault("c", 3))
    d.update({"b": 20, "d": 4}); print(d)
    print(d.pop("a"), d.popitem(), d)
    c = d.copy(); c.clear(); print(c)
    print(dict.fromkeys(["x", "y"], 0))
    print({"a": 1} | {"b": 2})


# 22. COMPREHENSIONS
# List: [expression for item in iterable if condition]
# Set: {expression for item in iterable}
# Dict: {key: value for item in iterable}
# Generator: (expression for item in iterable) - lazy.
def demo_22():
    nums = range(6)
    print([n*n for n in nums])
    print({n for n in nums if n % 2 == 0})
    print({n: n*n for n in nums})
    print(sum(n*n for n in nums))


# 23. FUNCTIONS
# def defines a function; return sends a result (otherwise None).
# Functions are objects; docstrings describe them.
# Parameters vs arguments; local scope; call with parentheses.
def square(n):
    """Return the square of n."""
    return n*n
def demo_23():
    print(square(5), square.__doc__)


# 24. FUNCTION ARGUMENTS
# Positional, keyword, default, *args, **kwargs.
# / marks positional-only; * marks keyword-only (Python 3.8+ syntax).
# Avoid mutable default values; use None then create inside.
def argument_example(a, b=10, *args, c=20, **kwargs):
    return a, b, args, c, kwargs
def demo_24():
    print(argument_example(1, 2, 3, 4, c=5, extra=6))
    def safe(items=None):
        if items is None: items = []
        items.append(1); return items
    print(safe(), safe())


# 25. SCOPE
# LEGB: Local, Enclosing, Global, Built-in.
# global binds module variable; nonlocal binds enclosing function variable.
def demo_25():
    x = "global demo"
    def outer():
        y = "outer"
        def inner():
            nonlocal y
            y = "changed"
            return y
        return inner(), y
    print(outer())
    # global keyword demo kept in function to avoid altering module globals:
    def change_global():
        global _scope_demo_value
        _scope_demo_value = 7
    change_global()
    print(_scope_demo_value)


# 26. LAMBDA
# lambda creates small anonymous function; one expression only.
# Useful with sorted(key=...), map, filter (comprehensions often clearer).
def demo_26():
    add = lambda a, b: a+b
    print(add(2, 3))
    data = [("a", 3), ("b", 1)]
    print(sorted(data, key=lambda item: item[1]))
    print(list(map(lambda x: x*x, [1, 2, 3])))
    print(list(filter(lambda x: x % 2, [1, 2, 3, 4])))


# 27. RECURSION
# Function calls itself. Needs base case; deep recursion may hit limit.
def factorial(n):
    if n < 0: raise ValueError("negative input")
    if n <= 1: return 1
    return n * factorial(n-1)
def demo_27():
    print(factorial(5))


# 28. BUILT-IN FUNCTIONS
# Common built-ins (Python reference includes the full list):
# abs, all, any, ascii, bin, breakpoint, callable, chr, compile,
# delattr, dir, divmod, enumerate, eval, exec, filter, format,
# getattr, globals, hasattr, hash, help, hex, id, input, isinstance,
# issubclass, iter, len, list, locals, map, max, min, next, object,
# oct, open, ord, pow, print, property, range, repr, reversed,
# round, set, setattr, slice, sorted, staticmethod, str, sum, super,
# tuple, type, vars, zip, __import__, and others documented for version.
# Avoid eval/exec on untrusted input.
def demo_28():
    print(abs(-5), all([True, True]), any([False, True]))
    print(bin(10), hex(255), oct(8), chr(65), ord("A"))
    print(divmod(9, 2), pow(2, 3), round(3.14159, 2))
    print(list(enumerate("abc")), list(zip([1, 2], ["a", "b"])))
    print(len("Python"), max([1, 3]), min([1, 3]), sum([1, 2, 3]))
    print(sorted([3, 1, 2]), list(reversed([1, 2, 3])))
    print(list(map(str, [1, 2])), list(filter(None, [0, 1, 2])))
    print(list(range(3)), list(slice(1, 3).__class__.__name__ for _ in [0]))
    print(isinstance(3, int), callable(print), repr("text"), id("text"))
    print(list(iter([4, 5])), next(iter([6, 7])))
    print(format(12, "b"), type(3), dir(str)[:5])


# 29. ITERATORS
# Iterable supplies iterator via iter(obj); iterator has next() via next().
# Iterator protocol: __iter__ returns self; __next__ raises StopIteration.
def demo_29():
    items = [10, 20, 30]
    it = iter(items)
    print(next(it), next(it), next(it))
    # next(it) now raises StopIteration


# 30. GENERATORS
# Generator function uses yield; values are produced lazily.
# Generator expression: (x for x in iterable); memory efficient.
def count_up(n):
    for i in range(n):
        yield i
def demo_30():
    g = count_up(3)
    print(next(g), list(g))
    print(sum(x*x for x in range(5)))


# 31. CLOSURES
# Inner function remembers variables from enclosing scope.
# Closure can preserve state without a global variable.
def make_counter():
    count = 0
    def counter():
        nonlocal count
        count += 1
        return count
    return counter
def demo_31():
    c = make_counter()
    print(c(), c(), c())


# 32. DECORATORS
# Decorator wraps/extends function behavior. @decorator syntax.
# Preserve metadata using functools.wraps.
def simple_decorator(func):
    from functools import wraps
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Before call")
        result = func(*args, **kwargs)
        print("After call")
        return result
    return wrapper
@simple_decorator
def decorated_greeting():
    return "Hello"
def demo_32():
    print(decorated_greeting())


# 33. OOP: CLASS & OBJECT
# Class defines behavior/data; object is instance.
# __init__ initializes; self refers to instance.
# Instance attributes vs class attributes; methods.
def demo_33():
    class Student:
        school = "Example School"  # class attribute
        def __init__(self, name, marks):
            self.name = name
            self.marks = marks
        def show(self):
            return f"{self.name}: {self.marks}"
    s = Student("Imran", 90)
    print(s.show(), s.school)


# 34. OOP FEATURES
# Encapsulation: organize/protect implementation (conventions, properties).
# Inheritance: reuse/extend; polymorphism: common interface, varied behavior.
# Abstraction: expose interface, hide implementation details.
def demo_34():
    class Animal:
        def speak(self): return "sound"
    class Dog(Animal):
        def speak(self): return "bark"
    print(Animal().speak(), Dog().speak())


# 35. DUNDER / MAGIC METHODS
# Examples: __init__, __str__, __repr__, __len__, __eq__, __lt__,
# __add__, __iter__, __next__, __getitem__, __contains__, __enter__/exit__.
# Implement only appropriate protocols; special methods are looked up on type.
def demo_35():
    class Box:
        def __init__(self, value): self.value = value
        def __str__(self): return f"Box({self.value})"
        def __repr__(self): return f"Box(value={self.value!r})"
        def __len__(self): return 1
        def __add__(self, other): return Box(self.value + other.value)
    b = Box(3); c = Box(4)
    print(str(b), repr(b), len(b), (b+c))


# 36. EXCEPTION HANDLING
# try / except / else / finally; raise; exception hierarchy.
# Catch specific exceptions, not blanket exceptions without reason.
def demo_36():
    try:
        print(10 / 0)
    except ZeroDivisionError as exc:
        print("Handled:", exc)
    else:
        print("No error")
    finally:
        print("Always runs")


# 37. CUSTOM EXCEPTIONS
# Define exception class inheriting from Exception.
def demo_37():
    class InvalidAgeError(Exception):
        pass
    try:
        age = -1
        if age < 0: raise InvalidAgeError("Age cannot be negative")
    except InvalidAgeError as e:
        print(e)


# 38. FILE HANDLING
# open(path, mode, encoding=...). Use with to close automatically.
# Modes: r read, w overwrite/create, a append, x exclusive-create;
# b binary, t text (default), + read/write.
# Prefer encoding="utf-8" for text. Paths can be pathlib.Path.
def demo_38():
    from pathlib import Path
    path = Path("python_notes_demo.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("Hello\nPython\n")
    with open(path, "r", encoding="utf-8") as f:
        print(f.read())
    with open(path, "a", encoding="utf-8") as f:
        f.write("Appended\n")
    # demo file is left in current working directory


# 39. FILE METHODS
# read(size), readline(), readlines(), write(), writelines(),
# seek(offset), tell(), flush(), close(); context manager preferred.
def demo_39():
    from io import StringIO
    f = StringIO("alpha\nbeta\n")
    print(f.readline().strip(), f.tell())
    f.seek(0); print(f.read()); f.close()


# 40. FILE FORMATS
# Text, CSV, JSON, binary, pickle (Python-specific; unsafe to load untrusted).
# JSON supports basic data structures; CSV handles tabular data.
def demo_40():
    import json, csv
    encoded = json.dumps({"name": "Imran", "numbers": [1, 2]})
    print(encoded, json.loads(encoded))
    # CSV in-memory demonstration
    from io import StringIO
    buf = StringIO()
    writer = csv.writer(buf); writer.writerow(["name", "score"])
    writer.writerow(["Imran", 90])
    print(buf.getvalue())


# 41. MODULES
# Module = Python file/package. import module, import as, from module import.
# __name__ is "__main__" when executed directly.
def demo_41():
    import math as m
    from statistics import mean
    print(m.sqrt(16), mean([1, 2, 3]))


# 42. PACKAGES
# Package organizes modules. Importable directories; regular packages
# often include __init__.py. Namespace packages can omit it.
# Use clear project structure and avoid shadowing standard-library names.
def demo_42():
    print("Packages are directories/modules imported by Python.")
    # Example: from my_package import module


# 43. MATH
# math: constants, ceil/floor, trunc, sqrt, factorial, gcd, lcm,
# log, exp, sin/cos/tan, degrees/radians, isfinite/isclose.
def demo_43():
    import math
    print(math.pi, math.sqrt(16), math.ceil(2.1), math.floor(2.9))
    print(math.factorial(5), math.gcd(12, 18), math.lcm(4, 6))
    print(math.isclose(0.1+0.2, 0.3))


# 44. RANDOM & STATISTICS
# random is for simulations, not cryptographic security.
# random: random, randint, randrange, choice, choices, shuffle, sample.
# statistics: mean, median, mode, stdev, variance, quantiles.
def demo_44():
    import random, statistics
    data = [1, 2, 3, 4, 5]
    print(random.randint(1, 6), random.choice(data))
    print(random.sample(data, 2))
    random.shuffle(data); print(data)
    print(statistics.mean(data), statistics.median(data))


# 45. DATETIME, TIME, CALENDAR
# datetime: date, time, datetime, timedelta, timezone.
# time: time-related clocks/sleep; calendar: calendar display/utilities.
def demo_45():
    import datetime, time, calendar
    now = datetime.datetime.now()
    print(now, now.date(), now.time())
    print(now + datetime.timedelta(days=7))
    print(time.time(), calendar.month(2026, 11))


# 46. OS, SYS, PATHLIB
# os: environment, directories, process-related helpers.
# sys: interpreter, argv, path, streams, exit.
# pathlib: object-oriented path manipulation (recommended).
def demo_46():
    import os, sys
    from pathlib import Path
    p = Path.cwd()
    print(p, p.name, p.exists(), sys.version.split()[0])
    print(os.getenv("PATH") is not None, sys.platform)
    # Path("folder/file.txt") / "child"; Path.read_text/write_text


# 47. COLLECTIONS
# collections: Counter, defaultdict, deque, namedtuple, ChainMap, UserDict,
# UserList, UserString. Useful specialized container types.
def demo_47():
    from collections import Counter, defaultdict, deque, namedtuple
    print(Counter("banana"))
    d = defaultdict(int); d["x"] += 1; print(d)
    q = deque([1, 2]); q.appendleft(0); q.append(3); q.popleft(); print(q)
    Point = namedtuple("Point", "x y"); print(Point(2, 3))


# 48. ITERTOOLS
# Infinite: count, cycle, repeat; terminating: accumulate, chain, compress,
# dropwhile, takewhile, filterfalse, groupby, islice, starmap, zip_longest.
# Combinatorics: product, permutations, combinations, combinations_with_replacement.
def demo_48():
    import itertools
    print(list(itertools.accumulate([1, 2, 3])))
    print(list(itertools.chain([1, 2], [3, 4])))
    print(list(itertools.combinations("ABC", 2)))
    print(list(itertools.permutations("AB", 2)))
    print(list(itertools.product([0, 1], repeat=2)))
    print(list(itertools.islice(itertools.count(10), 3)))


# 49. FUNCTOOLS & OPERATOR
# functools: reduce, partial, cache/lru_cache, wraps, singledispatch.
# operator: function forms of operators (itemgetter, attrgetter, add).
def demo_49():
    import functools, operator
    print(functools.reduce(operator.add, [1, 2, 3]))
    add10 = functools.partial(operator.add, 10)
    print(add10(5))
    @functools.lru_cache(maxsize=None)
    def fib(n):
        return n if n < 2 else fib(n-1)+fib(n-2)
    print(fib(10))


# 50. REGULAR EXPRESSIONS
# re: search, match, fullmatch, findall, finditer, sub, split.
# Patterns: ., ^, $, *, +, ?, {m,n}, [], (), |, \d, \w, \s.
# Raw strings r"..." avoid backslash confusion.
def demo_50():
    import re
    text = "Contact 123 and 456"
    print(re.findall(r"\d+", text))
    print(re.search(r"\d+", text).group())
    print(re.sub(r"\d+", "NUM", text))
    print(re.split(r"\s+", text))


# 51. JSON
# json.dumps/loads work with strings; dump/load with files.
# JSON keys are strings; supported values are limited to JSON types.
def demo_51():
    import json
    data = {"name": "Imran", "active": True, "items": [1, 2]}
    text = json.dumps(data, indent=2)
    print(text, json.loads(text))


# 52. CSV
# csv.reader/writer and DictReader/DictWriter.
# Use newline="" and encoding="utf-8" when opening CSV files.
def demo_52():
    import csv
    from io import StringIO
    buf = StringIO()
    w = csv.writer(buf); w.writerow(["name", "marks"]); w.writerow(["Imran", 90])
    buf.seek(0); print(list(csv.reader(buf)))


# 53. PICKLE
# pickle serializes Python objects. NEVER unpickle untrusted data.
def demo_53():
    import pickle
    data = {"numbers": [1, 2, 3]}
    payload = pickle.dumps(data)
    print(pickle.loads(payload))


# 54. SQLITE3
# sqlite3 provides embedded SQL databases. Parameterize queries;
# do not build SQL by concatenating untrusted strings.
def demo_54():
    import sqlite3
    con = sqlite3.connect(":memory:")
    cur = con.cursor()
    cur.execute("CREATE TABLE people (name TEXT, age INTEGER)")
    cur.execute("INSERT INTO people VALUES (?, ?)", ("Imran", 20))
    cur.execute("SELECT name, age FROM people")
    print(cur.fetchall())
    con.close()


# 55. LOGGING
# logging levels: DEBUG, INFO, WARNING, ERROR, CRITICAL.
# Prefer logging over print in applications. Configure handlers/formatters.
def demo_55():
    import logging
    logging.basicConfig(level=logging.WARNING)
    logging.warning("Example warning")


# 56. ARGPARSE
# argparse builds command-line interfaces with arguments/options.
def demo_56():
    import argparse
    parser = argparse.ArgumentParser(description="Example CLI")
    parser.add_argument("--name", default="Python")
    # Parsing actual command-line args is omitted in this demo
    print(parser.format_help())


# 57. SUBPROCESS
# subprocess runs external programs. Prefer argument lists and avoid shell=True
# with untrusted input. check=True raises on non-zero exit status.
def demo_57():
    import subprocess, sys
    result = subprocess.run([sys.executable, "-c", "print('child process')"],
                           capture_output=True, text=True, check=True)
    print(result.stdout.strip())


# 58. THREADING
# Threads suit I/O-bound tasks; shared data needs synchronization.
# Thread, Lock, Event, Condition, Queue. Daemon threads require care.
def demo_58():
    import threading
    t = threading.Thread(target=lambda: print("Thread ran"))
    t.start(); t.join()


# 59. MULTIPROCESSING
# Processes can parallelize CPU-heavy work; process startup/serialization
# costs exist. Use the __main__ guard, especially on Windows.
def demo_59():
    import multiprocessing
    print("CPU parallelism with processes; protect entry point.")
    print(multiprocessing.cpu_count())


# 60. ASYNCIO
# Async concurrency: async def, await, coroutine, event loop, Task.
# Useful for I/O concurrency; not automatically CPU parallelism.
def demo_60():
    import asyncio
    async def hello():
        await asyncio.sleep(0)
        return "async hello"
    print(asyncio.run(hello()))


# 61. SOCKETS
# socket supports network communication. TCP/UDP; networking needs
# error handling, timeouts, and security. Demo avoids external connections.
def demo_61():
    import socket
    print(socket.gethostname(), socket.AF_INET, socket.SOCK_STREAM)


# 62. QUEUE
# queue.Queue is thread-safe FIFO; LifoQueue, PriorityQueue.
# multiprocessing.Queue supports process communication.
def demo_62():
    from queue import Queue, LifoQueue
    q = Queue(); q.put(1); q.put(2); print(q.get(), q.get())
    s = LifoQueue(); s.put(1); s.put(2); print(s.get(), s.get())


# 63. HASHLIB
# hashlib provides digest algorithms. Hashing is not encryption.
# Password storage should use password-hashing schemes, not raw fast hashes.
def demo_63():
    import hashlib
    print(hashlib.sha256(b"example").hexdigest())


# 64. SECRETS
# secrets is for cryptographically strong random tokens/password material.
# Use instead of random for security-sensitive randomness.
def demo_64():
    import secrets
    print(secrets.token_hex(8), secrets.randbelow(10))


# 65. COPY
# Assignment binds another name; shallow copy copies outer object;
# deepcopy recursively copies nested objects (subject to object behavior).
def demo_65():
    import copy
    a = [[1, 2], [3, 4]]
    b = copy.copy(a); c = copy.deepcopy(a)
    a[0][0] = 99
    print(a, b, c)


# 66. PPRINT
# pprint prints nested structures more readably; pformat returns text.
def demo_66():
    from pprint import pprint, pformat
    data = {"students": [{"name": "Imran", "marks": [80, 90]}]}
    pprint(data); print(pformat(data))


# 67. ENUM
# Enum groups named constants; IntEnum interoperates with integers.
def demo_67():
    from enum import Enum, auto
    class Color(Enum):
        RED = auto()
        GREEN = auto()
    print(Color.RED, Color.RED.name, Color.RED.value)


# 68. TYPING
# Type hints document intent and support tools; Python does not enforce
# them automatically. Common: list[int], dict[str,int], Optional/Union,
# Callable, TypeVar, Protocol, Literal, TypedDict, Annotated.
def demo_68():
    from typing import Optional
    def greet(name: Optional[str]) -> str:
        return f"Hello {name or 'friend'}"
    print(greet("Imran"))


# 69. DATaclasses
# @dataclass generates useful methods for data-focused classes.
# fields, frozen, slots, default_factory are useful options.
def demo_69():
    from dataclasses import dataclass
    @dataclass
    class Point:
        x: int
        y: int
    print(Point(2, 3))


# 70. ABC
# abc: abstract base classes, abstractmethod, virtual subclass support.
def demo_70():
    from abc import ABC, abstractmethod
    class Shape(ABC):
        @abstractmethod
        def area(self): ...
    class Square(Shape):
        def __init__(self, side): self.side = side
        def area(self): return self.side ** 2
    print(Square(3).area())


# 71. CONTEXTLIB
# contextmanager creates context managers from generators;
# closing, suppress, ExitStack and helpers manage resource lifetimes.
def demo_71():
    from contextlib import contextmanager
    @contextmanager
    def managed():
        print("enter")
        try: yield "resource"
        finally: print("exit")
    with managed() as value: print(value)


# 72. INSPECT
# inspect introspects functions, classes, modules, signatures, frames.
def demo_72():
    import inspect
    def sample(a, b=1): return a+b
    print(inspect.signature(sample), inspect.isfunction(sample))


# 73. ASSERT & TESTING
# assert checks a condition during development (may be disabled with -O).
# unittest: TestCase, test methods, assertions, fixtures.
def demo_73():
    assert 2 + 2 == 4
    import unittest
    class ExampleTest(unittest.TestCase):
        def test_sum(self):
            self.assertEqual(2 + 2, 4)
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(ExampleTest)
    result = unittest.TextTestRunner(verbosity=0).run(suite)
    print(result.wasSuccessful())


# 74. DEBUGGING
# Use breakpoint(), pdb, traceback, IDE debugger, logging.
# Inspect variables, step, continue, stack; remove breakpoints before release.
def demo_74():
    import traceback
    try: int("not a number")
    except ValueError: print(traceback.format_exc().splitlines()[-1])
    # breakpoint()  # Uncomment to enter interactive debugger


# 75. MEMORY & OBJECT MODEL
# Names refer to objects. Mutable objects can be changed in-place.
# Immutable examples: int, float, bool, str, tuple (but tuple may contain
# mutable objects). Garbage collection/references manage object lifetime.
def demo_75():
    a = [1, 2]; b = a
    b.append(3)
    print(a, b, a is b)
    immutable = "abc"
    immutable = immutable + "d"
    print(immutable)


# 76. SHALLOW & DEEP COPY
# shallow copy copies outer container; inner references remain shared.
# deepcopy recursively copies nested structures where possible.
def demo_76():
    import copy
    original = [[1], [2]]
    shallow = copy.copy(original); deep = copy.deepcopy(original)
    original[0].append(9)
    print(original, shallow, deep)


# 77. DATA STRUCTURES
# Stack: list append/pop. Queue: deque popleft.
# Linked lists/tree/graph implementations are custom or provided by packages.
# Dict/set are hash-based; list/tuple are sequences.
def demo_77():
    from collections import deque
    stack = []; stack.append(1); stack.append(2); print(stack.pop())
    q = deque([1, 2]); q.append(3); print(q.popleft())


# 78. ALGORITHMS
# Linear search O(n); binary search O(log n) on sorted data.
# Sorting: sorted()/list.sort() (Timsort, typically O(n log n)).
# Big-O describes growth, not exact runtime.
def demo_78():
    data = [4, 1, 3, 2]
    print(sorted(data))
    target = 3
    print(target in data)  # membership for list: linear search


# 79. PYTHONIC CODING
# Prefer readable code, comprehensions where clear, enumerate, zip,
# context managers, pathlib, f-strings, unpacking, EAFP where appropriate.
def demo_79():
    names = ["a", "b", "c"]
    for i, name in enumerate(names, start=1): print(i, name)
    a, b = [1, 2]
    print(a, b)


# 80. ADVANCED: DESCRIPTORS
# Descriptor protocol: __get__, __set__, __delete__. Properties are
# descriptor-based; descriptors can control attribute access.
def demo_80():
    class Positive:
        def __set_name__(self, owner, name): self.name = name
        def __get__(self, obj, owner=None):
            if obj is None: return self
            return obj.__dict__.get(self.name)
        def __set__(self, obj, value):
            if value <= 0: raise ValueError("must be positive")
            obj.__dict__[self.name] = value
    class Product:
        price = Positive()
    p = Product(); p.price = 10; print(p.price)


# 81. METACLASSES
# Metaclasses customize class creation; type is the default metaclass.
# Most code should use simpler tools (decorators, inheritance, descriptors).
def demo_81():
    class Meta(type):
        def __new__(mcls, name, bases, namespace):
            return super().__new__(mcls, name, bases, namespace)
    class Example(metaclass=Meta):
        pass
    print(type(Example))


# 82. MRO & SUPER
# MRO (method resolution order) determines attribute lookup in inheritance.
# super() cooperatively calls next implementation in MRO.
def demo_82():
    class A:
        def speak(self): return "A"
    class B(A):
        def speak(self): return "B" + super().speak()
    print(B().speak(), B.mro())


# 83. PROPERTIES
# @property exposes method as attribute; setters/deleters validate values.
def demo_83():
    class Person:
        def __init__(self, age): self._age = age
        @property
        def age(self): return self._age
        @age.setter
        def age(self, value):
            if value < 0: raise ValueError("age cannot be negative")
            self._age = value
    p = Person(20); p.age = 21; print(p.age)


# 84. SLOTS
# __slots__ can restrict instance attributes and may reduce memory in some
# cases. It affects inheritance/weakrefs and should be measured.
def demo_84():
    class Point:
        __slots__ = ("x", "y")
        def __init__(self, x, y): self.x, self.y = x, y
    print(Point(1, 2).x)


# 85. OBJECT MODEL
# Everything is an object. Attributes, classes, functions and types have
# protocols. Special methods are usually invoked by syntax/type machinery.
def demo_85():
    print(type(1), type(str), isinstance("x", str))
    print("abc".__len__(), len("abc"))


# 86. VIRTUAL ENVIRONMENTS
# Create: python -m venv .venv
# Windows activate: .venv\\Scripts\\activate
# Unix/macOS: source .venv/bin/activate
# Deactivate: deactivate. Isolate project dependencies.
def demo_86():
    import sys
    print(sys.prefix, sys.base_prefix)
    print("Create and activate a venv using the commands in comments.")


# 87. PIP
# pip installs packages; use python -m pip.
# Commands: install, uninstall, list, show, freeze, upgrade.
# Requirements: python -m pip freeze > requirements.txt
def demo_87():
    import subprocess, sys
    print("pip version:")
    subprocess.run([sys.executable, "-m", "pip", "--version"], check=False)


# 88. PROJECT STRUCTURE
# Typical project:
# project/
#   pyproject.toml
#   README.md
#   src/package_name/
#   tests/
#   .venv/
# Keep configuration, source, tests and docs organized.
def demo_88():
    from pathlib import Path
    print(Path.cwd(), "Use src/, tests/, README, pyproject.toml.")


# 89. PEP 8
# Style guide: 4 spaces, snake_case functions/variables, CapWords classes,
# constants UPPER_CASE, readable lines, imports grouped, docstrings.
# Style is a convention; consistency and readability matter.
def demo_89():
    variable_name = 1
    CONSTANT_VALUE = 2
    print(variable_name, CONSTANT_VALUE)


# 90. PRACTICE & NEXT STEPS
# Practice: small programs, tests, projects, read docs, inspect errors.
# Projects: calculator, CLI todo, file organizer, CSV analyzer,
# SQLite app, API client, automation scripts.
# Useful resources: docs.python.org, PEP 8, standard-library docs.
def demo_90():
    tasks = ["Practice", "Build", "Test", "Refactor", "Document"]
    for task in tasks: print(task)


# ============================================================
# MAIN: Uncomment ONE or MORE demo calls to run.
# ============================================================
def main():
    # demo_01()
    # demo_02()
    # demo_03()
    # demo_04()
    # demo_05()
    # demo_06()
    # demo_07()
    # demo_08()
    # demo_09()
    # demo_10()
    # demo_11()
    # demo_12()
    # demo_13()
    # demo_14()
    # demo_15()
    # demo_16()
    # demo_17()
    # demo_18()
    # demo_19()
    # demo_20()
    # demo_21()
    # demo_22()
    # demo_23()
    # demo_24()
    # demo_25()
    # demo_26()
    # demo_27()
    # demo_28()
    # demo_29()
    # demo_30()
    # demo_31()
    # demo_32()
    # demo_33()
    # demo_34()
    # demo_35()
    # demo_36()
    # demo_37()
    # demo_38()
    # demo_39()
    # demo_40()
    # demo_41()
    # demo_42()
    # demo_43()
    # demo_44()
    # demo_45()
    # demo_46()
    # demo_47()
    # demo_48()
    # demo_49()
    # demo_50()
    # demo_51()
    # demo_52()
    # demo_53()
    # demo_54()
    # demo_55()
    # demo_56()
    # demo_57()
    # demo_58()
    # demo_59()
    # demo_60()
    # demo_61()
    # demo_62()
    # demo_63()
    # demo_64()
    # demo_65()
    # demo_66()
    # demo_67()
    # demo_68()
    # demo_69()
    # demo_70()
    # demo_71()
    # demo_72()
    # demo_73()
    # demo_74()
    # demo_75()
    # demo_76()
    # demo_77()
    # demo_78()
    # demo_79()
    # demo_80()
    # demo_81()
    # demo_82()
    # demo_83()
    # demo_84()
    # demo_85()
    # demo_86()
    # demo_87()
    # demo_88()
    # demo_89()
    # demo_90()
    pass


if __name__ == "__main__":
    main()
