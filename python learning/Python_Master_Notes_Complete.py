"""
PYTHON MASTER NOTES — 100+ Topics
=================================
Single-file learning reference with runnable demo functions and comments.

HOW TO USE:
1. Scroll to main() at the bottom.
2. Uncomment the demo(s) you want to run, e.g. demo_12().
3. Run: python Python_Master_Notes_Complete.py

Safety: demos are local/educational. Some examples show commented network,
subprocess, package installation, or destructive operations; these are not
executed unless you uncomment/modify them.
"""


def demo_001():
    """01. Python Introduction, Syntax, and Execution"""
    # Python is a high-level, interpreted, general-purpose language.
    # Python code executes top-to-bottom. Indentation defines blocks.
    # Convention: 4 spaces; do not mix tabs and spaces.
    print("Hello, Python!")
    # Comments: # single-line; triple-quoted strings are often used as docstrings.

def demo_002():
    """02. Variables, Naming, and Assignment"""
    # Variables refer to objects. Python is dynamically typed.
    name = "Imran"
    age = 20
    price = 99.5
    is_student = True
    a = b = 10
    x, y = 3, 4                 # unpacking assignment
    x, y = y, x                 # swap without temporary variable
    # Naming: snake_case; avoid keywords; names cannot start with a digit.
    print(name, age, price, is_student)

def demo_003():
    """03. Core Data Types and type()"""
    # int, float, complex, bool, str, list, tuple, range, dict, set, frozenset
    # NoneType (None), bytes, bytearray, memoryview
    print(type(10), type(2.5), type(2+3j), type(True), type(None))
    print(type("text"), type([1]), type((1,)), type({}), type({1, 2}))
    # isinstance is usually preferable to type(...) for type checks.
    print(isinstance(10, int))

def demo_004():
    """04. Type Conversion / Casting"""
    print(int("42"), float("3.5"), str(10), bool(0))
    print(list("abc"), tuple([1, 2]), set([1, 1, 2]))
    # int conversion truncates a float toward zero; it does not round.
    print(int(3.99), round(3.99))
    # Some conversions raise ValueError or TypeError.

def demo_005():
    """05. Input, Output, and Print Options"""
    # input() always returns a string.
    # name = input("Name: ")
    # age = int(input("Age: "))
    print("A", "B", "C", sep="-", end="!\n")
    print("value:", 12)
    # f-strings: formatting and expression evaluation
    n = 12.3456
    print(f"{n:.2f}", f"{n:>10.2f}", f"{n=}")

def demo_006():
    """06. Operators"""
    # Arithmetic: + - * / // % **
    # Comparison: == != > < >= <=
    # Logical: and or not
    # Assignment: = += -= *= /= //= %= **= etc.
    # Bitwise: & | ^ ~ << >>
    # Membership: in, not in
    # Identity: is, is not (identity != equality)
    a, b = 7, 3
    print(a+b, a-b, a*b, a/b, a//b, a%b, a**b)
    print(a > b, a == b, a and b, a | b, a in [7, 8])

def demo_007():
    """07. Operator Precedence and Expressions"""
    # Use parentheses to make complex expressions clearer.
    print(2 + 3 * 4, (2 + 3) * 4)
    # Short-circuit: and/or may return an operand, not necessarily bool.
    print(0 or "fallback", 1 and "value")

def demo_008():
    """08. Conditional Statements"""
    score = 75
    if score >= 80:
        result = "A"
    elif score >= 70:
        result = "B"
    else:
        result = "Needs improvement"
    print(result)
    # Conditional expression:
    print("Pass" if score >= 40 else "Fail")

def demo_009():
    """09. Loops: for, while, nested loops"""
    for i in range(1, 5):       # start, stop-exclusive, step
        print(i)
    count = 0
    while count < 3:
        print("while", count)
        count += 1
    # Nested loops
    for r in range(2):
        for c in range(3):
            print(r, c)

def demo_010():
    """10. Loop Control: break, continue, pass, else"""
    for x in range(5):
        if x == 2:
            continue
        if x == 4:
            break
        print(x)
    else:
        print("loop completed without break")
    # pass is a placeholder statement.
    for _ in range(1):
        pass

def demo_011():
    """11. Strings: Creation, Indexing, Slicing, Immutability"""
    s = "Python"
    print(s[0], s[-1], s[1:4], s[::-1])
    # Strings are immutable: assigning s[0] = ... is invalid.
    # Concatenate / repeat:
    print("Py" + "thon", "ha" * 3)
    # Escape sequences: \n \t \\ \' \"; raw strings r"..."
    print("line1\nline2", r"C:\new\folder")

def demo_012():
    """12. String Methods: Full Common Reference"""
    s = "  Hello Python  "
    print(s.lower(), s.upper(), s.title(), s.capitalize(), s.swapcase())
    print(s.strip(), s.lstrip(), s.rstrip())
    print("banana".replace("a", "o"), "a-b-c".split("-"))
    print("-".join(["a", "b", "c"]), "a,b,c".split(","))
    print("abc".find("b"), "abc".index("b"), "abc".count("a"))
    print("abc".startswith("a"), "abc".endswith("c"))
    print("42".isdigit(), "abc".isalpha(), "abc42".isalnum())
    print("abc".islower(), "ABC".isupper(), "Hello World".istitle())
    print("   ".isspace(), "hello".isprintable())
    print("abc".center(9, "-"), "abc".ljust(6), "abc".rjust(6), "7".zfill(3))
    print("a\tb".expandtabs(4))
    print("hello world".partition(" "), "hello world".rpartition(" "))
    print("a b".split(), "a\nb".splitlines())
    # Additional: removeprefix, removesuffix, maketrans, translate, format, format_map
    print("filename.txt".removesuffix(".txt"))
    print("prefix_text".removeprefix("prefix_"))
    print("abc".translate(str.maketrans("abc", "123")))
    print("{} {}".format("Python", 3), "{x}".format_map({"x": "ok"}))

def demo_013():
    """13. Lists: Creation, Indexing, Slicing, Nested Lists"""
    nums = [10, 20, 30, 40]
    print(nums[0], nums[-1], nums[1:3], nums[::-1])
    nums[1] = 99                    # mutable
    matrix = [[1, 2], [3, 4]]
    print(matrix[1][0])
    nums += [50]                     # extend by iterable
    print(nums)

def demo_014():
    """14. List Methods: Full Common Reference"""
    a = [3, 1, 2]
    a.append(4)                      # one object at end
    a.extend([5, 6])                 # iterable elements
    a.insert(0, 0)
    a.remove(3)                      # first matching value; ValueError if absent
    popped = a.pop()                 # remove by index / last by default
    a.sort()                          # in place; key/reverse supported
    a.reverse()                       # in place
    copy_a = a.copy()
    print(a, popped, copy_a, a.count(2), a.index(2))
    # del a[index], del a[start:stop], a.clear()
    # sorted(iterable) returns a new sorted list.

def demo_015():
    """15. Tuples and Tuple Packing/Unpacking"""
    t = (10, 20, 30)
    single = (5,)                    # comma makes singleton tuple
    packed = 1, 2, 3
    a, b, c = packed
    a, *middle, c = [1, 2, 3, 4, 5]
    print(t, single, a, middle, c)
    # Tuples are immutable; nested mutable objects can still mutate.

def demo_016():
    """16. Tuple Methods and Operations"""
    t = (1, 2, 1, 3)
    print(t.count(1), t.index(2))
    print(t + (4,), t * 2, 2 in t, len(t), min(t), max(t), sum(t))

def demo_017():
    """17. Sets: Creation and Set Logic"""
    s = {1, 2, 3}
    empty_set = set()                 # {} is an empty dictionary
    print(s, 2 in s)
    # Sets are unordered, unique, and cannot contain unhashable objects.
    s.add(4)
    s.update([5, 6])
    print(s)

def demo_018():
    """18. Set Methods and Operations"""
    a, b = {1, 2, 3}, {3, 4, 5}
    print(a.union(b), a | b)
    print(a.intersection(b), a & b)
    print(a.difference(b), a - b)
    print(a.symmetric_difference(b), a ^ b)
    print(a.issubset(b), a.issuperset(b), a.isdisjoint(b))
    a.difference_update(b); a.intersection_update({1, 2})
    a.symmetric_difference_update({2, 8})
    a.discard(99)                     # no error if missing
    # remove raises KeyError if missing; pop removes arbitrary item; clear empties.

def demo_019():
    """19. Frozen Sets"""
    fs = frozenset([1, 2, 2, 3])
    print(fs, fs.union({4}), fs.intersection({2, 3}))
    # Immutable and hashable (when contents hashable); useful as dict keys / set members.

def demo_020():
    """20. Dictionaries: Creation, Access, Update, Nested"""
    d = {"name": "Imran", "age": 20}
    print(d["name"], d.get("missing", "default"))
    d["age"] = 21
    d["city"] = "Dhaka"
    nested = {"student": {"name": "A", "marks": [80, 90]}}
    print(nested["student"]["marks"][0])
    print("age" in d, len(d))

def demo_021():
    """21. Dictionary Methods"""
    d = {"a": 1, "b": 2}
    print(d.keys(), d.values(), d.items())
    print(d.pop("a"), d.popitem())   # popitem: last inserted pair
    d.setdefault("c", 3)
    d.update({"d": 4})
    copy_d = d.copy()
    print(copy_d)
    # dict.fromkeys(keys, value); clear(); del d[key]

def demo_022():
    """22. Comprehensions: List, Set, Dict, Generator"""
    list_comp = [x*x for x in range(5) if x % 2 == 0]
    set_comp = {x % 3 for x in range(10)}
    dict_comp = {x: x*x for x in range(4)}
    gen_expr = (x*x for x in range(4))
    print(list_comp, set_comp, dict_comp, next(gen_expr))

def demo_023():
    """23. Functions: Definition, Return, Docstring"""
    def add(a, b):
        """Return the sum of two values."""
        return a + b
    def no_return():
        print("No explicit return means None.")
    print(add(2, 3), no_return(), add.__doc__)

def demo_024():
    """24. Function Arguments: All Major Types"""
    def f(required, default=10, *args, named, **kwargs):
        print(required, default, args, named, kwargs)
    f(1, 2, 3, 4, named=5, extra=6)
    # Positional-only (/) and keyword-only (*) separators:
    def g(a, /, b, *, c):
        return a+b+c
    print(g(1, 2, c=3))
    # Unpacking calls: f(*sequence), f(**mapping) (matching names required).

def demo_025():
    """25. Scope: LEGB, global, nonlocal"""
    x = "global"
    def outer():
        y = "outer"
        def inner():
            nonlocal y
            y = "changed"
            return y
        inner()
        return y
    print(outer(), x)
    # LEGB: Local, Enclosing, Global, Built-in.
    # global lets a function assign a module variable; use sparingly.

def demo_026():
    """26. Lambda, map, filter, reduce"""
    from functools import reduce
    square = lambda x: x*x
    print(square(4))
    print(list(map(square, [1, 2, 3])))
    print(list(filter(lambda x: x % 2, range(6))))
    print(reduce(lambda a, b: a+b, [1, 2, 3], 0))
    # Prefer comprehensions when clearer.

def demo_027():
    """27. Recursion and Recursion Limit"""
    def factorial(n):
        if n <= 1:
            return 1
        return n * factorial(n-1)
    print(factorial(5))
    # Recursive calls consume stack; iteration often avoids recursion-depth issues.
    # sys.getrecursionlimit()/setrecursionlimit() exist; avoid raising limit blindly.

def demo_028():
    """28. Built-in Functions: Extensive Reference"""
    # abs, all, any, ascii, bin, bool, breakpoint, bytearray, bytes, callable
    # chr, classmethod, compile, complex, delattr, dict, dir, divmod, enumerate
    # eval, exec, filter, float, format, frozenset, getattr, globals, hasattr
    # hash, help, hex, id, input, int, isinstance, issubclass, iter, len, list
    # locals, map, max, memoryview, min, next, object, oct, open, ord, pow
    # print, property, range, repr, reversed, round, set, setattr, slice
    # sorted, staticmethod, str, sum, super, tuple, type, vars, zip, __import__
    values = [1, 2, 3]
    print(len(values), sum(values), min(values), max(values))
    print(sorted(values), list(reversed(values)), list(enumerate(values)))
    print(list(zip(["a", "b"], [1, 2])), all(values), any(values))
    print(divmod(10, 3), pow(2, 3), bin(10), hex(16), oct(8))
    print(ord("A"), chr(65), abs(-4), round(3.14159, 2))
    print(list(range(2, 8, 2)), list(map(str, values)))
    # eval/exec can execute code: never use on untrusted input.

def demo_029():
    """29. Iterators: iter, next, StopIteration"""
    items = [10, 20]
    it = iter(items)
    print(next(it), next(it))
    # next(iterator, default) avoids StopIteration when exhausted.
    print(next(it, "finished"))
    class Counter:
        def __init__(self, limit): self.i, self.limit = 0, limit
        def __iter__(self): return self
        def __next__(self):
            if self.i >= self.limit: raise StopIteration
            self.i += 1
            return self.i
    print(list(Counter(3)))

def demo_030():
    """30. Generators and yield"""
    def count_up(n):
        for i in range(n):
            yield i
    def chain_values():
        yield from [1, 2, 3]
    print(list(count_up(4)), list(chain_values()))
    # Generator expressions are lazy; generators can be exhausted once.

def demo_031():
    """31. Closures"""
    def make_multiplier(factor):
        def multiply(value):
            return value * factor
        return multiply
    double = make_multiplier(2)
    print(double(5))
    # Closure captures variables from enclosing scope.

def demo_032():
    """32. Decorators"""
    from functools import wraps
    def announce(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            print("Calling", func.__name__)
            return func(*args, **kwargs)
        return wrapper
    @announce
    def greet(name):
        return f"Hello {name}"
    print(greet("Python"))
    # Decorators can be parameterized; wraps preserves metadata.

def demo_033():
    """33. OOP: Class, Object, Constructor, Instance/Class Attributes"""
    class Student:
        school = "DIU"                # class attribute
        def __init__(self, name, age):
            self.name = name          # instance attribute
            self.age = age
        def show(self):
            return f"{self.name}: {self.age}, {self.school}"
    s = Student("A", 20)
    print(s.show(), Student.school)

def demo_034():
    """34. OOP Concepts: Encapsulation, Inheritance, Polymorphism, Abstraction"""
    # Python convention: _protected; __name name-mangling (not true access control).
    class Parent:
        def speak(self): return "Parent"
    class Child(Parent):
        def speak(self): return "Child"  # overriding / polymorphism
    print(Parent().speak(), Child().speak())
    # Abstract classes are covered in section 70.

def demo_035():
    """35. Magic / Dunder Methods"""
    class Box:
        def __init__(self, value): self.value = value
        def __str__(self): return f"Box({self.value})"
        def __repr__(self): return f"Box(value={self.value!r})"
        def __len__(self): return 1
        def __add__(self, other): return Box(self.value + other.value)
        def __eq__(self, other): return isinstance(other, Box) and self.value == other.value
    b = Box(2)
    print(str(b), repr(b), len(b), (b + Box(3)), b == Box(2))
    # Other dunders: __iter__, __next__, __getitem__, __setitem__, __contains__,
    # __enter__, __exit__, __call__, __hash__, __lt__, __getattr__, etc.

def demo_036():
    """36. Exception Handling"""
    try:
        number = int("123")
    except ValueError as error:
        print("Invalid:", error)
    else:
        print("Converted:", number)
    finally:
        print("Always runs (typically for cleanup).")
    # Catch specific exceptions; avoid broad except unless re-raising/handling carefully.

def demo_037():
    """37. Raise Exceptions and Custom Exceptions"""
    class AgeError(ValueError):
        pass
    def check_age(age):
        if age < 0:
            raise AgeError("Age cannot be negative")
    try:
        check_age(-1)
    except AgeError as e:
        print(e)
    # raise; re-raises inside an exception handler.
    # Exception chaining: raise NewError(...) from original_error.

def demo_038():
    """38. File Handling: Modes, Context Manager, Paths"""
    from pathlib import Path
    path = Path("python_notes_demo.txt")
    # Modes: r read, w overwrite/create, a append/create, x exclusive create
    # + enables both reading and writing; b binary; t text (default).
    with open(path, "w", encoding="utf-8") as f:
        f.write("Hello file!\nSecond line\n")
    with open(path, "r", encoding="utf-8") as f:
        print(f.read())
    # File closes automatically at end of with-block.
    # Avoid writing to important files during practice.

def demo_039():
    """39. File Methods, Cursor, and Reading Strategies"""
    # read(), read(size), readline(), readlines()
    # write(str), writelines(iterable) (writelines adds no separators)
    # seek(offset), tell(), flush(), close()
    from io import StringIO
    f = StringIO("one\ntwo\n")
    print(f.readline(), f.tell())
    f.seek(0)
    print(f.read(3))
    # Real files can also use seek/tell, with mode-specific limitations.

def demo_040():
    """40. Text, Binary, Encoding, and Serialization Concepts"""
    # Text files encode strings (UTF-8 commonly); binary files use bytes.
    data = b"ABC"
    print(data, data.decode("utf-8"), "ABC".encode("utf-8"))
    # Binary mode examples: open(path, "rb"), open(path, "wb")
    # Serialization examples: JSON for interoperable data; pickle for Python objects.

def demo_041():
    """41. Modules and import styles"""
    import math
    import math as m
    from math import sqrt
    print(math.pi, m.sqrt(16), sqrt(9))
    # __name__ == "__main__" protects executable entry point.

def demo_042():
    """42. Packages, __init__, and Module Search"""
    # A package is commonly a directory with __init__.py.
    # import package.module; relative imports work within packages.
    # sys.path, PYTHONPATH, and module resolution affect imports.
    # Avoid naming files after standard modules (e.g., random.py, json.py).

def demo_043():
    """43. math Module"""
    import math
    print(math.sqrt(16), math.ceil(2.2), math.floor(2.8))
    print(math.factorial(5), math.gcd(12, 18), math.lcm(4, 6))
    print(math.sin(math.pi/2), math.cos(0), math.log(8, 2))
    print(math.isfinite(1.0), math.isclose(0.1+0.2, 0.3))
    # Explore math: fabs, fmod, trunc, copysign, degrees, radians, hypot, prod, comb, perm.

def demo_044():
    """44. random and statistics Modules"""
    import random, statistics
    print(random.randint(1, 6), random.randrange(0, 10, 2))
    print(random.choice(["a", "b"]), random.sample(range(10), 3))
    # random.shuffle mutable list; random.seed controls repeatability.
    data = [1, 2, 3, 4, 5]
    print(statistics.mean(data), statistics.median(data), statistics.mode(data))
    print(statistics.stdev(data), statistics.variance(data))
    # Random is not suitable for passwords/security; use secrets.

def demo_045():
    """45. datetime, time, calendar"""
    from datetime import datetime, date, time, timedelta
    now = datetime.now()
    print(now, date.today(), time(14, 30))
    print(now.strftime("%Y-%m-%d %H:%M"))
    print(datetime.strptime("2026-01-01", "%Y-%m-%d"))
    print(date.today() + timedelta(days=7))
    import calendar
    print(calendar.month(2026, 1), calendar.isleap(2024))
    # Time zones: datetime.timezone, zoneinfo.ZoneInfo (Python 3.9+).

def demo_046():
    """46. os, sys, pathlib"""
    import os, sys
    from pathlib import Path
    print(sys.version, sys.platform, os.getcwd())
    p = Path.cwd() / "example.txt"
    print(p.name, p.suffix, p.parent, p.exists())
    # os.listdir, os.mkdir, os.makedirs, os.remove, os.rename, os.environ
    # pathlib mkdir, glob, rglob, read_text, write_text, stat
    # Be cautious with destructive file operations.

def demo_047():
    """47. collections Module"""
    from collections import Counter, defaultdict, deque, namedtuple, OrderedDict
    print(Counter("banana"))
    dd = defaultdict(int); dd["x"] += 1; print(dd)
    q = deque([1, 2]); q.append(3); q.appendleft(0); q.pop(); q.popleft()
    Point = namedtuple("Point", "x y")
    print(Point(2, 3))
    # Counter, defaultdict, deque, namedtuple, OrderedDict, ChainMap, UserDict,
    # UserList, UserString are useful tools.

def demo_048():
    """48. itertools Module"""
    import itertools
    print(list(itertools.chain([1, 2], [3])))
    print(list(itertools.product("AB", repeat=2)))
    print(list(itertools.permutations([1, 2], 2)))
    print(list(itertools.combinations([1, 2, 3], 2)))
    print(list(itertools.accumulate([1, 2, 3])))
    print(list(itertools.takewhile(lambda x: x < 3, [1, 2, 3, 1])))
    # Also cycle, repeat, count, groupby, dropwhile, islice, zip_longest.

def demo_049():
    """49. functools and operator"""
    from functools import partial, lru_cache, cache, reduce, wraps
    from operator import add, itemgetter
    print(reduce(add, [1, 2, 3]))
    add5 = partial(add, 5); print(add5(10))
    print(itemgetter(1)(["a", "b"]))
    @lru_cache(maxsize=None)
    def fib(n):
        return n if n < 2 else fib(n-1)+fib(n-2)
    print(fib(10), fib.cache_info())
    # functools: total_ordering, singledispatch, cmp_to_key, cached_property.

def demo_050():
    """50. Regular Expressions: re"""
    import re
    text = "Email: user@example.com; phone: 123-456"
    print(re.findall(r"\d+", text))
    print(re.search(r"Email", text).group())
    print(re.sub(r"\d", "#", text))
    print(re.split(r"[; ]+", text))
    # Patterns: . ^ $ * + ? {m,n} [] () | \\d \\w \\s; flags: IGNORECASE, MULTILINE.
    # Use raw strings r"..." for patterns; validate carefully.

def demo_051():
    """51. JSON"""
    import json
    obj = {"name": "A", "scores": [1, 2]}
    json_text = json.dumps(obj, indent=2)
    print(json_text, json.loads(json_text))
    # File APIs: json.dump(obj, file), json.load(file)
    # JSON supports limited data types; custom objects need conversion.

def demo_052():
    """52. CSV"""
    import csv
    from io import StringIO
    stream = StringIO()
    writer = csv.writer(stream)
    writer.writerow(["name", "score"])
    writer.writerow(["A", 90])
    stream.seek(0)
    print(stream.read())
    # Real files: open(..., newline="", encoding="utf-8")
    # csv.reader, csv.writer, DictReader, DictWriter.

def demo_053():
    """53. pickle and safe serialization"""
    import pickle
    # pickle serializes Python-specific objects. NEVER unpickle untrusted data.
    obj = {"a": [1, 2]}
    blob = pickle.dumps(obj)
    print(pickle.loads(blob))
    # Pickle files use rb/wb. Prefer JSON for trusted interoperable formats.

def demo_054():
    """54. SQLite Database and CRUD"""
    import sqlite3
    conn = sqlite3.connect(":memory:")  # in-memory demo
    cur = conn.cursor()
    cur.execute("CREATE TABLE students(id INTEGER PRIMARY KEY, name TEXT, marks REAL)")
    cur.execute("INSERT INTO students(name, marks) VALUES (?, ?)", ("A", 90))
    cur.execute("SELECT * FROM students")
    print(cur.fetchall())
    cur.execute("UPDATE students SET marks=? WHERE name=?", (95, "A"))
    cur.execute("DELETE FROM students WHERE name=?", ("missing",))
    conn.commit()
    conn.close()
    # Parameterize queries (?), never concatenate user input into SQL.

def demo_055():
    """55. Logging"""
    import logging
    # Basic configuration should typically happen once near application startup.
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    logging.debug("debug")
    logging.info("information")
    logging.warning("warning")
    logging.error("error")
    logging.critical("critical")
    # Logger, handlers, formatters, levels, exception logging.

def demo_056():
    """56. argparse: Command-Line Arguments"""
    # Example intended as a standalone script (parse_args is deliberately not run here).
    import argparse
    parser = argparse.ArgumentParser(description="Example CLI")
    parser.add_argument("--name", default="Python")
    parser.add_argument("--count", type=int, default=1)
    # args = parser.parse_args()
    # print(args.name, args.count)
    # argparse supports positional args, choices, required, nargs, subcommands.

def demo_057():
    """57. subprocess"""
    import subprocess, sys
    # Safer basic pattern: pass argument list; avoid shell=True with untrusted inputs.
    # result = subprocess.run([sys.executable, "-c", "print('hello')"],
    #                         capture_output=True, text=True, check=True)
    # print(result.stdout)
    # subprocess.run, Popen, stdout/stderr, returncode, timeout.

def demo_058():
    """58. Threading and Synchronization"""
    import threading
    # Threads useful for I/O-bound concurrency; CPython GIL affects CPU-bound threads.
    def worker():
        print("worker")
    t = threading.Thread(target=worker)
    t.start()
    t.join()
    # Lock, RLock, Event, Condition, Semaphore, ThreadPoolExecutor.
    # Shared mutable data may need synchronization.

def demo_059():
    """59. Multiprocessing"""
    # Processes can parallelize CPU-heavy tasks; startup/serialization overhead matters.
    # Guard process creation with if __name__ == "__main__" on many platforms.
    # multiprocessing.Process, Pool, Queue, Pipe, shared memory.
    # Example (activate when running as a script):
    # from multiprocessing import Process
    # def work(): print("process")
    # if __name__ == "__main__":
    #     p = Process(target=work); p.start(); p.join()

def demo_060():
    """60. asyncio: async, await, tasks"""
    import asyncio
    async def async_demo():
        await asyncio.sleep(0)
        return "done"
    # Run from a normal script: asyncio.run(async_demo())
    # async def, await, Task, gather, create_task, asyncio.sleep.
    # Use asyncio for cooperative I/O concurrency, not automatically faster CPU work.

def demo_061():
    """61. Networking: sockets and HTTP basics"""
    # socket networking fundamentals: host, port, TCP/UDP, client/server.
    # Avoid connecting to unknown systems or exposing sensitive data.
    # import socket; socket.socket(); bind/listen/accept or connect/send/recv.
    # For HTTP APIs, requests/httpx are common third-party libraries.

def demo_062():
    """62. queue and producer-consumer"""
    from queue import Queue
    q = Queue()
    q.put("task")
    print(q.get())
    q.task_done()
    # Queue thread-safe; multiprocessing.Queue for processes; asyncio.Queue for async.

def demo_063():
    """63. hashlib: Hashes"""
    import hashlib
    print(hashlib.sha256(b"hello").hexdigest())
    # Hashes are not encryption. For passwords use dedicated password hashing
    # (e.g. scrypt, bcrypt, Argon2), not raw SHA256.

def demo_064():
    """64. secrets: Secure Randomness"""
    import secrets
    print(secrets.token_hex(8), secrets.choice("abcdef"))
    # secrets is designed for tokens and security-sensitive randomness.

def demo_065():
    """65. copy: Shallow and Deep Copy"""
    import copy
    original = [[1, 2], [3, 4]]
    shallow = copy.copy(original)
    deep = copy.deepcopy(original)
    original[0][0] = 99
    print(original, shallow, deep)
    # Shallow copy shares nested objects; deep copy recursively copies.

def demo_066():
    """66. pprint and representation"""
    from pprint import pprint
    data = {"items": [{"x": 1}, {"y": 2}]}
    pprint(data)
    # repr() helps debugging; str() is display-oriented.

def demo_067():
    """67. enum"""
    from enum import Enum, IntEnum, auto
    class Status(Enum):
        NEW = auto()
        DONE = auto()
    print(Status.NEW, Status.NEW.name, Status.NEW.value)
    # Enums provide named constants.

def demo_068():
    """68. typing: Type Hints"""
    from typing import Optional, Union, Any, Callable, Iterable, Sequence
    def total(values: Iterable[int]) -> int:
        return sum(values)
    name: str = "Python"
    maybe: Optional[str] = None
    # Type hints aid tooling; Python does not enforce them automatically.
    # Explore generics, TypeVar, Protocol, Literal, TypedDict, Annotated, overload.
    print(total([1, 2, 3]), name, maybe)

def demo_069():
    """69. dataclasses"""
    from dataclasses import dataclass, field
    @dataclass
    class User:
        name: str
        tags: list = field(default_factory=list)
    u = User("A")
    u.tags.append("python")
    print(u)
    # dataclass creates useful methods; frozen=True, slots=True options.

def demo_070():
    """70. Abstract Base Classes"""
    from abc import ABC, abstractmethod
    class Shape(ABC):
        @abstractmethod
        def area(self): pass
    class Square(Shape):
        def __init__(self, side): self.side = side
        def area(self): return self.side * self.side
    print(Square(3).area())

def demo_071():
    """71. Context Managers and contextlib"""
    from contextlib import contextmanager
    @contextmanager
    def managed_demo():
        print("start")
        try:
            yield "resource"
        finally:
            print("cleanup")
    with managed_demo() as resource:
        print(resource)
    # Context managers manage resource lifetimes; with open(...) is common.

def demo_072():
    """72. inspect: Introspection"""
    import inspect
    def sample(a, b=2): return a+b
    print(inspect.signature(sample), inspect.isfunction(sample))
    # inspect: signature, getmembers, getsource (availability varies), stack.

def demo_073():
    """73. Assertions and unittest"""
    assert 2 + 2 == 4
    # Assertions are for development checks; Python -O can remove them.
    # unittest: TestCase, test methods, assertEqual, assertRaises.
    # pytest is a popular third-party test runner.

def demo_074():
    """74. Debugging"""
    # Techniques: read tracebacks, print debugging, breakpoint()/pdb,
    # VS Code debugger, minimal reproducible examples, logging, unit tests.
    # breakpoint() launches debugger (avoid leaving unwanted breakpoints).

def demo_075():
    """75. Memory, References, Identity, Garbage Collection"""
    import sys, gc
    x = [1, 2]
    y = x
    print(x is y, x == y, sys.getsizeof(x))
    # Python variables reference objects. ref counts + cyclic GC in CPython.
    # sys.getsizeof is shallow; gc module helps inspect/manage garbage collection.

def demo_076():
    """76. Mutable vs Immutable; Aliasing"""
    a = [1, 2]
    b = a
    c = a.copy()
    b.append(3)
    print(a, b, c, a is b, a is c)
    # Mutable: list, dict, set; immutable examples: int, str, tuple (tuple contents caveat).

def demo_077():
    """77. Data Structures: Stack, Queue, Linked List, Tree, Graph"""
    # Stack (LIFO): list.append / list.pop
    stack = []; stack.append(1); stack.append(2); print(stack.pop())
    # Queue: collections.deque
    from collections import deque
    queue = deque([1, 2]); queue.append(3); print(queue.popleft())
    # Linked lists, trees, graphs often require custom classes or libraries.
    # Learn node, edge, adjacency list/matrix, traversal and invariants.

def demo_078():
    """78. Algorithms: Searching, Sorting, Complexity"""
    def linear_search(values, target):
        for i, value in enumerate(values):
            if value == target: return i
        return -1
    def binary_search(values, target):  # sorted input required
        lo, hi = 0, len(values)-1
        while lo <= hi:
            mid = (lo + hi)//2
            if values[mid] == target: return mid
            if values[mid] < target: lo = mid+1
            else: hi = mid-1
        return -1
    print(linear_search([4, 2, 7], 7), binary_search([1, 2, 3, 4], 3))
    # Sorting: sorted(), list.sort(); algorithm topics: bubble, selection, insertion,
    # merge, quick, heap, BFS, DFS, greedy, dynamic programming.
    # Complexity notation: O(1), O(log n), O(n), O(n log n), O(n^2), O(2^n).

def demo_079():
    """79. Pythonic Style and Common Idioms"""
    # Prefer readable code, enumerate instead of manual index, zip paired iterables,
    # comprehensions for simple transforms, context managers, pathlib, f-strings.
    names = ["A", "B"]
    for i, name in enumerate(names, start=1):
        print(i, name)
    # EAFP ("try first") often preferable to overly defensive type-checking.

def demo_080():
    """80. Descriptors"""
    # Descriptor protocol: __get__, __set__, __delete__; properties use descriptors.
    class Descriptor:
        def __get__(self, instance, owner): return "descriptor value"
    class Demo:
        item = Descriptor()
    print(Demo().item)
    # Advanced: descriptor protocol affects attribute access.

def demo_081():
    """81. Metaclasses"""
    # Metaclasses customize class creation; type is the default metaclass.
    class Meta(type):
        def __new__(mcls, name, bases, namespace):
            return super().__new__(mcls, name, bases, namespace)
    class Example(metaclass=Meta):
        pass
    print(type(Example))
    # Advanced topic: use only when simpler patterns are insufficient.

def demo_082():
    """82. MRO and super()"""
    class A:
        def method(self): return "A"
    class B(A):
        def method(self): return "B -> " + super().method()
    print(B().method(), B.__mro__)
    # Multiple inheritance uses C3 linearization; super follows MRO.

def demo_083():
    """83. Properties"""
    class Celsius:
        def __init__(self, value): self._value = value
        @property
        def value(self): return self._value
        @value.setter
        def value(self, new_value):
            if new_value < -273.15: raise ValueError("Below absolute zero")
            self._value = new_value
    c = Celsius(20); c.value = 25; print(c.value)

def demo_084():
    """84. __slots__"""
    class Compact:
        __slots__ = ("x", "y")
        def __init__(self, x, y): self.x, self.y = x, y
    p = Compact(1, 2)
    print(p.x, p.y)
    # Slots restrict ordinary instance attributes and may reduce memory;
    # inheritance, weakrefs, and tooling have caveats.

def demo_085():
    """85. Python Object Model and Attribute Access"""
    # Objects have identity, type, value. Attributes: __dict__ (when present),
    # class attributes, instance attributes, descriptors, __getattribute__/__getattr__.
    # setattr/getattr/delattr; isinstance/issubclass; hash/equality contracts.

def demo_086():
    """86. Virtual Environments"""
    # Windows PowerShell:
    # py -m venv .venv
    # .\.venv\Scripts\Activate.ps1
    # deactivate
    # Linux/macOS: python3 -m venv .venv; source .venv/bin/activate

def demo_087():
    """87. pip, requirements, package installation"""
    # python -m pip install package_name
    # python -m pip list; python -m pip show package_name
    # python -m pip freeze > requirements.txt
    # python -m pip install -r requirements.txt
    # Upgrade, uninstall, editable install, package versions, dependency conflicts.

def demo_088():
    """88. Project Structure and Packaging Basics"""
    # Example:
    # project/
    #   README.md
    #   pyproject.toml
    #   src/package_name/__init__.py
    #   tests/
    #   .venv/
    # Use imports, tests, virtual environment, configuration, and version control.
    # Avoid committing secrets, generated files, or virtual environments.

def demo_089():
    """89. PEP 8, Documentation, and Git"""
    # PEP 8: naming, spacing, line length, imports, readable code.
    # Docstrings, README, type hints, comments explaining WHY.
    # Git basics: git init, add, commit, status, log, branch, merge, pull, push.

def demo_090():
    """90. Practice Projects: Beginner to Intermediate"""
    # Starter project ideas:
    # 1. Calculator  2. Number guessing  3. Quiz  4. To-do list
    # 5. Contact book  6. Expense tracker  7. File organizer
    # 8. Text word-counter  9. CSV grade manager  10. SQLite CRUD
    # 11. API client  12. Automation script  13. Web scraper (respect terms)
    # 14. Tkinter GUI  15. Flask/FastAPI web app

def demo_091():
    """91. Pattern Printing and Loop Practice"""
    for row in range(1, 5):
        print("*" * row)
    for row in range(4, 0, -1):
        print("*" * row)
    # Practice square, triangle, inverted triangle, pyramid, numeric patterns.

def demo_092():
    """92. Number Theory and Math Problem Patterns"""
    def is_prime(n):
        if n < 2: return False
        for k in range(2, int(n**0.5)+1):
            if n % k == 0: return False
        return True
    def gcd(a, b):
        while b: a, b = b, a % b
        return abs(a)
    print(is_prime(17), gcd(24, 18))
    # Practice: factors, primes, factorial, palindrome, Armstrong, Fibonacci.

def demo_093():
    """93. Data Analysis Basics: NumPy/Pandas (third-party)"""
    # Install in a venv: python -m pip install numpy pandas
    # NumPy: ndarray, shape, dtype, indexing, slicing, vectorization, broadcasting.
    # pandas: Series, DataFrame, read_csv, head, info, describe, loc, iloc,
    # missing values, duplicates, groupby, merge, pivot, plotting.
    # These libraries are intentionally not imported here; install first.

def demo_094():
    """94. Visualization Basics (third-party)"""
    # Install matplotlib (and optional seaborn).
    # pyplot: figure, plot, scatter, bar, hist, labels, title, legend, grid.
    # Explore plotly for interactive charts.

def demo_095():
    """95. Web Development Basics"""
    # HTML/CSS/HTTP basics; backend Python frameworks: Flask, Django, FastAPI.
    # REST endpoints, JSON, request/response, routing, validation, authentication.
    # Keep secrets in environment variables; never expose credentials.

def demo_096():
    """96. APIs and Requests"""
    # Install: python -m pip install requests
    # Example (only when network access is permitted):
    # import requests
    # response = requests.get("https://example.com", timeout=10)
    # response.raise_for_status()
    # print(response.text)
    # Learn HTTP methods, status codes, headers, JSON, timeout, error handling.

def demo_097():
    """97. Web Scraping and Responsible Automation"""
    # Libraries: requests, BeautifulSoup; browser automation: Playwright.
    # Respect robots rules, website terms, rate limits, privacy, and copyright.
    # Avoid scraping private data or bypassing access restrictions.

def demo_098():
    """98. GUI Programming"""
    # Tkinter is included with many Python installations.
    # Concepts: window, widgets, layout, event callbacks, event loop.
    # Other options: PySide/PyQt, Kivy (third-party).

def demo_099():
    """99. Security and Secure Coding"""
    # Do not hardcode passwords/API keys; use environment variables/secret storage.
    # Avoid eval/exec on untrusted inputs, unsafe pickle, shell=True with input.
    # Validate inputs; parameterize SQL; TLS/HTTPS; least privilege.
    # Password hashing should use a password-hashing algorithm, not a fast hash.

def demo_100():
    """100. Further Python Topics and Learning Checklist"""
    # Explore Python language reference and standard-library documentation:
    # - annotations, generics, protocols, typing, async context managers
    # - Unicode, codecs, locale, decimal, fractions
    # - import system, packaging, wheels, build tools
    # - profiling (cProfile), benchmarking (timeit), tracing, coverage
    # - memory profiling, performance, C extensions, Python C API
    # - interpreter differences, CPython, PyPy, implementation details
    # This file is a broad study guide; Python's ecosystem is too large to enumerate
    # every library, method, feature, or release-specific change in one static file.


def main():
    """Select demos to execute by uncommenting calls below."""
    # demo_001()  # 01. Python Introduction, Syntax, and Execution
    # demo_002()  # 02. Variables, Naming, and Assignment
    # demo_003()  # 03. Core Data Types and type()
    # demo_004()  # 04. Type Conversion / Casting
    # demo_005()  # 05. Input, Output, and Print Options
    # demo_006()  # 06. Operators
    # demo_007()  # 07. Operator Precedence and Expressions
    # demo_008()  # 08. Conditional Statements
    # demo_009()  # 09. Loops: for, while, nested loops
    # demo_010()  # 10. Loop Control: break, continue, pass, else
    # demo_011()  # 11. Strings: Creation, Indexing, Slicing, Immutability
    # demo_012()  # 12. String Methods: Full Common Reference
    # demo_013()  # 13. Lists: Creation, Indexing, Slicing, Nested Lists
    # demo_014()  # 14. List Methods: Full Common Reference
    # demo_015()  # 15. Tuples and Tuple Packing/Unpacking
    # demo_016()  # 16. Tuple Methods and Operations
    # demo_017()  # 17. Sets: Creation and Set Logic
    # demo_018()  # 18. Set Methods and Operations
    # demo_019()  # 19. Frozen Sets
    # demo_020()  # 20. Dictionaries: Creation, Access, Update, Nested
    # demo_021()  # 21. Dictionary Methods
    # demo_022()  # 22. Comprehensions: List, Set, Dict, Generator
    # demo_023()  # 23. Functions: Definition, Return, Docstring
    # demo_024()  # 24. Function Arguments: All Major Types
    # demo_025()  # 25. Scope: LEGB, global, nonlocal
    # demo_026()  # 26. Lambda, map, filter, reduce
    # demo_027()  # 27. Recursion and Recursion Limit
    # demo_028()  # 28. Built-in Functions: Extensive Reference
    # demo_029()  # 29. Iterators: iter, next, StopIteration
    # demo_030()  # 30. Generators and yield
    # demo_031()  # 31. Closures
    # demo_032()  # 32. Decorators
    # demo_033()  # 33. OOP: Class, Object, Constructor, Instance/Class Attributes
    # demo_034()  # 34. OOP Concepts: Encapsulation, Inheritance, Polymorphism, Abstraction
    # demo_035()  # 35. Magic / Dunder Methods
    # demo_036()  # 36. Exception Handling
    # demo_037()  # 37. Raise Exceptions and Custom Exceptions
    # demo_038()  # 38. File Handling: Modes, Context Manager, Paths
    # demo_039()  # 39. File Methods, Cursor, and Reading Strategies
    # demo_040()  # 40. Text, Binary, Encoding, and Serialization Concepts
    # demo_041()  # 41. Modules and import styles
    # demo_042()  # 42. Packages, __init__, and Module Search
    # demo_043()  # 43. math Module
    # demo_044()  # 44. random and statistics Modules
    # demo_045()  # 45. datetime, time, calendar
    # demo_046()  # 46. os, sys, pathlib
    # demo_047()  # 47. collections Module
    # demo_048()  # 48. itertools Module
    # demo_049()  # 49. functools and operator
    # demo_050()  # 50. Regular Expressions: re
    # demo_051()  # 51. JSON
    # demo_052()  # 52. CSV
    # demo_053()  # 53. pickle and safe serialization
    # demo_054()  # 54. SQLite Database and CRUD
    # demo_055()  # 55. Logging
    # demo_056()  # 56. argparse: Command-Line Arguments
    # demo_057()  # 57. subprocess
    # demo_058()  # 58. Threading and Synchronization
    # demo_059()  # 59. Multiprocessing
    # demo_060()  # 60. asyncio: async, await, tasks
    # demo_061()  # 61. Networking: sockets and HTTP basics
    # demo_062()  # 62. queue and producer-consumer
    # demo_063()  # 63. hashlib: Hashes
    # demo_064()  # 64. secrets: Secure Randomness
    # demo_065()  # 65. copy: Shallow and Deep Copy
    # demo_066()  # 66. pprint and representation
    # demo_067()  # 67. enum
    # demo_068()  # 68. typing: Type Hints
    # demo_069()  # 69. dataclasses
    # demo_070()  # 70. Abstract Base Classes
    # demo_071()  # 71. Context Managers and contextlib
    # demo_072()  # 72. inspect: Introspection
    # demo_073()  # 73. Assertions and unittest
    # demo_074()  # 74. Debugging
    # demo_075()  # 75. Memory, References, Identity, Garbage Collection
    # demo_076()  # 76. Mutable vs Immutable; Aliasing
    # demo_077()  # 77. Data Structures: Stack, Queue, Linked List, Tree, Graph
    # demo_078()  # 78. Algorithms: Searching, Sorting, Complexity
    # demo_079()  # 79. Pythonic Style and Common Idioms
    # demo_080()  # 80. Descriptors
    # demo_081()  # 81. Metaclasses
    # demo_082()  # 82. MRO and super()
    # demo_083()  # 83. Properties
    # demo_084()  # 84. __slots__
    # demo_085()  # 85. Python Object Model and Attribute Access
    # demo_086()  # 86. Virtual Environments
    # demo_087()  # 87. pip, requirements, package installation
    # demo_088()  # 88. Project Structure and Packaging Basics
    # demo_089()  # 89. PEP 8, Documentation, and Git
    # demo_090()  # 90. Practice Projects: Beginner to Intermediate
    # demo_091()  # 91. Pattern Printing and Loop Practice
    # demo_092()  # 92. Number Theory and Math Problem Patterns
    # demo_093()  # 93. Data Analysis Basics: NumPy/Pandas (third-party)
    # demo_094()  # 94. Visualization Basics (third-party)
    # demo_095()  # 95. Web Development Basics
    # demo_096()  # 96. APIs and Requests
    # demo_097()  # 97. Web Scraping and Responsible Automation
    # demo_098()  # 98. GUI Programming
    # demo_099()  # 99. Security and Secure Coding
    # demo_100()  # 100. Further Python Topics and Learning Checklist

if __name__ == '__main__':
    main()
