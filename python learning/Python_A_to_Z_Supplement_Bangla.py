"""
PYTHON A-to-Z SUPPLEMENT (BANGLA COMMENTS)
==========================================
এটি আগের Python Master Notes 100-topic ফাইলের পরিপূরক।
আগের topic পুনরাবৃত্তি না করে gaps/advanced details ও built-in catalog যোগ করা হয়েছে.

HOW TO RUN:
- এই ফাইলের main() থেকে একটি supplement_demo_XXX() uncomment করুন।
- Terminal: python Python_A_to_Z_Supplement_Bangla.py
- এটি learning reference; সব library/framework এর full documentation নয়।
- Destructive/network/security-sensitive examples comments হিসেবে রাখা হয়েছে।
"""


def supplement_demo_001():
    """১. match-case (Structural Pattern Matching)"""
    # কেন: একাধিক নির্দিষ্ট pattern অনুযায়ী value/structure মিলিয়ে কাজ করতে switch-এর
    # বিকল্প হিসেবে ব্যবহার হয়। Python 3.10+। এটি শুধু value matching নয়, sequence,
    # mapping, class pattern-ও match করতে পারে।
    def match_demo(value):
        match value:
            case 0:
                return "zero"
            case 1 | 2:
                return "one or two"
            case [first, second]:
                return f"two items: {first}, {second}"
            case {"name": name, "age": age}:
                return f"{name} is {age}"
            case _:
                return "no pattern matched"
    
    print(match_demo(2))
    print(match_demo([10, 20]))
    print(match_demo({"name": "A", "age": 20}))

def supplement_demo_002():
    """২. Walrus operator (:=)"""
    # কেন: expression-এর মধ্যেই value assign করা যায়। তবে readability নষ্ট হলে ব্যবহার করবেন না।
    values = [1, 2, 3, 4]
    if (count := len(values)) > 3:
        print("Length:", count)
    # while loop-এ input condition একবারে assign+check করার use-case আছে।

def supplement_demo_003():
    """৩. Built-in Functions—Complete catalogue (Python 3.x)"""
    # Built-in namespace-এ অনেক function ও type/class আছে। নিচে Python 3.x-এর
    # প্রধান built-in নামগুলোর catalogue ও পৃথক mini examples। Built-in তালিকা
    # version অনুযায়ী বদলাতে পারে; official docs-এর Built-in Functions অংশ দেখুন।
    # Built-in functions / constructors catalogue:
    # abs, all, any, ascii, bin, breakpoint, callable, chr, compile, delattr,
    # dir, divmod, eval, exec, format, getattr, globals, hasattr, hash, help,
    # hex, id, input, isinstance, issubclass, iter, len, locals, max, min,
    # next, oct, open, ord, pow, print, repr, reversed, round, set, setattr,
    # slice, sorted, sum, vars, __import__
    #
    # Built-in types/constructors (কিছু callable type, technically function নয়):
    # bool, bytearray, bytes, complex, dict, float, frozenset, int, list,
    # memoryview, object, range, str, tuple, type
    #
    # Decorator / descriptor / class-related builtins:
    # property, staticmethod, classmethod, super
    #
    # All examples below:
    print(abs(-8))
    print(all([True, True]), any([False, True]))
    print(ascii("বাংলা"), bin(10), hex(10), oct(10))
    print(callable(print), chr(65), ord("A"))
    print(divmod(17, 5), format(3.1415, ".2f"))
    obj = {"x": 10}
    print(getattr(obj, "keys")(), hasattr(obj, "x"))
    print(hash("immutable string"), id(obj))
    print(isinstance(5, int), issubclass(bool, int))
    it = iter([1, 2]); print(next(it), next(it))
    print(len("Python"), list(reversed([1, 2, 3])))
    print(pow(2, 5), round(3.14159, 2), sum([1, 2, 3]))
    print(sorted([3, 1, 2]), slice(1, 4))
    # input(), help(), breakpoint(), open(), eval(), exec(), compile()
    # নিচেরগুলো interactive/unsafe context-এ; অপরিচিত input-এ eval/exec করবেন না।
    # help(str); dir(str); vars(object_with___dict__)

def supplement_demo_004():
    """৪. Built-ins—Function by function explanation"""
    # এটি আগের catalogue-কে ব্যাখ্যা করে। প্রতিটি নামের উদ্দেশ্য বুঝে প্রয়োজনে
    # demo call করুন। input() terminal থেকে string নেয়; print() output দেয়;
    # open() file access করে। eval/exec code execute করে—trusted code ছাড়া নয়.
    # abs(x): magnitude; all(iterable): সব truthy; any(iterable): অন্তত একটি truthy
    # ascii(x): ASCII-safe repr; bin/oct/hex: base conversion string
    # breakpoint(): debugger; callable(x): callable কি না
    # chr(n)/ord(c): Unicode codepoint ↔ character
    # compile(source,...): source compile; eval: expression evaluate; exec: statements execute
    # delattr/setattr/getattr/hasattr: attribute manipulation
    # dir(x): names discover; divmod(a,b): quotient/remainder pair
    # format(x,spec): format protocol; globals/locals: namespaces
    # hash(x): hashable object-এর hash; id(x): object identity token
    # isinstance/issubclass: type relationships; iter/next: iteration
    # len/max/min/reversed/sorted/sum: iterable operations
    # pow(x,y[,mod]): power; print: output; repr: developer representation
    # round: rounding; slice: slice object; vars: __dict__-like namespace
    # __import__: import machinery entry point; ordinary import preferred
    # range: immutable integer sequence; type constructors: bool/int/float/str/list/etc.
    # property/classmethod/staticmethod/super: class system helpers

def supplement_demo_005():
    """৫. Truthiness, bool rules, and custom truth value"""
    # কেন: if/while-এ object-এর truth value পরীক্ষা হয়। empty collection, 0, None,
    # False সাধারণত False; non-empty/nonzero objects True। custom class __bool__ বা
    # __len__ দিয়ে truthiness নির্ধারণ করতে পারে.
    class Basket:
        def __init__(self, items):
            self.items = items
        def __len__(self):
            return len(self.items)
    
    print(bool([]), bool([0]), bool(0), bool(""), bool(None))
    print(bool(Basket([])), bool(Basket(["apple"])))

def supplement_demo_006():
    """৬. None, sentinel, and identity"""
    # কেন: None অনুপস্থিত/অজানা value বোঝায়। None-এর সঙ্গে equality নয়, identity
    # check (is None) প্রচলিত। default value হিসেবে mutable object সরাসরি দেবেন না.
    def find_item(items, target):
        for item in items:
            if item == target:
                return item
        return None
    
    result = find_item([1, 2, 3], 9)
    if result is None:
        print("not found")
    # Sentinel ব্যবহার:
    _MISSING = object()
    def get_value(value=_MISSING):
        if value is _MISSING:
            return "argument omitted"
        return value

def supplement_demo_007():
    """৭. Mutable default argument—pitfall ও safe pattern"""
    # কেন: default argument function তৈরি হওয়ার সময় একবার evaluate হয়। list/dict default
    # হলে call-গুলোর মধ্যে একই object ভাগ হয়ে যায়.
    # ভুল pattern (এভাবে ব্যবহার না করাই ভালো):
    # def append_item(item, container=[]):
    #     container.append(item)
    #     return container
    # সঠিক pattern:
    def append_item(item, container=None):
        if container is None:
            container = []
        container.append(item)
        return container
    print(append_item("a"), append_item("b"))

def supplement_demo_008():
    """৮. Function signature, inspect, annotations"""
    # কেন: function কী arguments নেয় তা inspect করে API/tooling তৈরি করা যায়।
    # Type annotations তথ্য দেয়; runtime-এ automatic validation করে না.
    import inspect
    def sample(a: int, b: str = "x", *, enabled: bool = True) -> str:
        return b * a if enabled else b
    print(inspect.signature(sample))
    print(sample.__annotations__)

def supplement_demo_009():
    """৯. First-class function, higher-order function"""
    # কেন: function-কে variable-এ রাখা, অন্য function-এ পাঠানো, return করা যায়।
    # এটি callback, decorator, strategy pattern ইত্যাদির ভিত্তি.
    def greet(name):
        return f"Hello {name}"
    def apply(func, value):
        return func(value)
    print(apply(greet, "Python"))

def supplement_demo_010():
    """১০. Function positional-only ও keyword-only"""
    # কেন: API-র argument কীভাবে দেওয়া যাবে তা স্পষ্ট ও নিয়ন্ত্রিত করা যায়.
    def connect(host, port, /, timeout=5, *, secure=True):
        return host, port, timeout, secure
    print(connect("localhost", 8000, secure=False))

def supplement_demo_011():
    """১১. String formatting—format specifier guide"""
    # কেন: output report, decimal precision, padding, date/number presentation ইত্যাদিতে
    # formatting দরকার। f-string সাধারণত সবচেয়ে readable.
    value = 1234.567
    print(f"{value:.2f}")       # decimal precision
    print(f"{value:,.2f}")      # thousands separator
    print(f"{value:>12}")       # right align
    print(f"{value:<12}")       # left align
    print(f"{value:^12}")       # center
    print(f"{value:0>8}")       # zero fill
    print(f"{255:#x}")          # hexadecimal prefix
    print(f"{0.25:.1%}")        # percent
    # str.format(): positional/named; format_map(); f-string expression.

def supplement_demo_012():
    """১২. Unicode, encoding, normalization"""
    # কেন: বাংলা/অন্যান্য ভাষা, emoji, file/network data ঠিকভাবে সংরক্ষণ ও তুলনার জন্য
    # encoding জানা প্রয়োজন। UTF-8 বহুল ব্যবহৃত। visually identical text-এর Unicode
    # representation আলাদা হতে পারে; normalization কাজে লাগে.
    import unicodedata
    text = "বাংলা"
    encoded = text.encode("utf-8")
    decoded = encoded.decode("utf-8")
    print(encoded, decoded)
    print(unicodedata.normalize("NFC", text))
    # file open(..., encoding="utf-8") explicit encoding ব্যবহার করুন।

def supplement_demo_013():
    """১৩. bytes, bytearray, memoryview"""
    # কেন: binary data, network payload, file formats, mutable byte buffers-এ লাগে.
    # bytes immutable; bytearray mutable; memoryview buffer-কে copy ছাড়াই view করতে পারে.
    b = bytes([65, 66, 67])
    ba = bytearray(b)
    ba[0] = 90
    mv = memoryview(ba)
    print(b, ba, mv[0], mv.tobytes())

def supplement_demo_014():
    """১৪. Decimal—financial precision"""
    # কেন: binary float অনেক decimal fraction exact represent করতে পারে না। টাকা বা
    # precision-sensitive decimal arithmetic-এ Decimal উপযুক্ত (সঠিক rounding policy
    # নির্ধারণ করতে হবে).
    from decimal import Decimal, ROUND_HALF_UP
    print(0.1 + 0.2)
    amount = Decimal("0.1") + Decimal("0.2")
    print(amount)
    print(Decimal("2.345").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))

def supplement_demo_015():
    """১৫. Fraction—rational numbers"""
    # কেন: numerator/denominator আকারে exact rational calculation করা যায়.
    from fractions import Fraction
    print(Fraction(1, 3) + Fraction(1, 6))
    print(Fraction("0.25"))

def supplement_demo_016():
    """১৬. Heap / priority queue: heapq"""
    # কেন: priority অনুযায়ী দ্রুত smallest item বের করা; scheduling, top-k, Dijkstra
    # algorithm ইত্যাদিতে ব্যবহার হয়. Python heap সাধারণত min-heap.
    import heapq
    h = [5, 2, 8, 1]
    heapq.heapify(h)
    heapq.heappush(h, 3)
    print(heapq.heappop(h))
    print(heapq.nsmallest(2, [9, 2, 7, 1]))

def supplement_demo_017():
    """১৭. bisect—sorted list insertion/search"""
    # কেন: sorted list-এ insertion position binary search দিয়ে খুঁজতে. insertion
    # নিজেই list shifting-এর কারণে O(n) হতে পারে.
    import bisect
    a = [1, 3, 5, 7]
    pos = bisect.bisect_left(a, 4)
    bisect.insort(a, 4)
    print(pos, a)

def supplement_demo_018():
    """১৮. array module"""
    # কেন: একই primitive numeric type-এর compact array (list-এর তুলনায় কিছু ক্ষেত্রে
    # কম memory); NumPy-এর বিকল্প নয়, তবে standard library.
    from array import array
    numbers = array("i", [1, 2, 3])
    numbers.append(4)
    print(numbers, numbers.itemsize)

def supplement_demo_019():
    """১৯. weakref"""
    # কেন: object-কে strongly ধরে না রেখে reference রাখা—cache/registry-তে কিছু use-case.
    # সব object weak-referenceable নয়.
    import weakref
    class Item: pass
    obj = Item()
    ref = weakref.ref(obj)
    print(ref() is obj)
    del obj
    print(ref())

def supplement_demo_020():
    """২০. itertools—আরও advanced patterns"""
    # কেন: iterator pipeline, efficient grouping, slicing, repeated iteration,
    # combination/ permutation generation ইত্যাদি.
    import itertools
    print(list(itertools.islice(itertools.count(10), 5)))
    print(list(itertools.cycle([1, 2])))  # সীমিত করে দেখুন
    print(list(itertools.repeat("x", 3)))
    print(list(itertools.dropwhile(lambda x: x < 3, [1, 2, 3, 1])))
    print(list(itertools.zip_longest([1, 2], ["a"], fillvalue="?")))

def supplement_demo_021():
    """২১. collections—আরও advanced patterns"""
    # কেন: dict/list-এর specialized patterns; frequency, deque, mapping overlays,
    # custom containers.
    from collections import Counter, ChainMap, UserDict, UserList, UserString
    counts = Counter("mississippi")
    print(counts.most_common(2))
    base = {"theme": "dark"}
    override = {"theme": "light"}
    print(ChainMap(override, base)["theme"])

def supplement_demo_022():
    """২২. Mapping unpacking, merge, views"""
    # কেন: dict merge, function call expansion, view objects নিয়ে কাজ সহজ হয়.
    d1 = {"a": 1}
    d2 = {"b": 2}
    merged = {**d1, **d2}
    print(merged)
    def show(**kwargs):
        print(kwargs)
    show(**merged)
    # dict views dynamic; iteration চলাকালে size পরিবর্তন এড়িয়ে চলুন।

def supplement_demo_023():
    """২৩. sorting-এর key, stable sort, custom order"""
    # কেন: custom criteria-তে sort করতে. Python sort stable—equal key-এর items
    # original relative order বজায় রাখে.
    students = [{"name": "B", "marks": 80}, {"name": "A", "marks": 80},
                 {"name": "C", "marks": 90}]
    print(sorted(students, key=lambda x: (-x["marks"], x["name"])))

def supplement_demo_024():
    """২৪. Binary search variations"""
    # কেন: sorted array-তে দ্রুত target locate বা insertion boundary বের করতে.
    def lower_bound(a, target):
        lo, hi = 0, len(a)
        while lo < hi:
            mid = (lo + hi) // 2
            if a[mid] < target:
                lo = mid + 1
            else:
                hi = mid
        return lo
    print(lower_bound([1, 2, 2, 2, 4], 2))

def supplement_demo_025():
    """২৫. Sorting algorithms practice (selection / insertion)"""
    # কেন: algorithm mechanics বোঝার জন্য; বাস্তবে Python-এর built-in sorting
    # অধিকাংশ ক্ষেত্রে ব্যবহার করুন.
    def insertion_sort(a):
        a = a[:]
        for i in range(1, len(a)):
            value = a[i]
            j = i - 1
            while j >= 0 and a[j] > value:
                a[j+1] = a[j]
                j -= 1
            a[j+1] = value
        return a
    print(insertion_sort([5, 3, 1, 4, 2]))

def supplement_demo_026():
    """২৬. BFS ও DFS—Graph traversal"""
    # কেন: graph/tree traversal, connectivity, shortest path (unweighted graph BFS),
    # searching. Graph adjacency list-এ রাখা হয়েছে.
    from collections import deque
    graph = {1: [2, 3], 2: [4], 3: [4], 4: []}
    def bfs(graph, start):
        seen, q, order = {start}, deque([start]), []
        while q:
            node = q.popleft()
            order.append(node)
            for nxt in graph.get(node, []):
                if nxt not in seen:
                    seen.add(nxt); q.append(nxt)
        return order
    def dfs(graph, start):
        seen, stack, order = set(), [start], []
        while stack:
            node = stack.pop()
            if node in seen: continue
            seen.add(node); order.append(node)
            stack.extend(reversed(graph.get(node, [])))
        return order
    print(bfs(graph, 1), dfs(graph, 1))

def supplement_demo_027():
    """২৭. Dynamic programming starter"""
    # কেন: overlapping subproblem ও optimal substructure থাকলে repeated computation
    # কমানো যায়. Fibonacci memoization/iterative example.
    def fib_dp(n):
        if n < 2: return n
        dp = [0, 1]
        for _ in range(2, n+1):
            dp.append(dp[-1] + dp[-2])
        return dp[n]
    print(fib_dp(10))

def supplement_demo_028():
    """২৮. Time complexity measuring: timeit"""
    # কেন: code কত দ্রুত চলে তা repeatable benchmark দিয়ে তুলনা; একবারের timing
    # বিশ্বাসযোগ্য নয়.
    import timeit
    print(timeit.timeit("sum(range(100))", number=10000))

def supplement_demo_029():
    """২৯. Profiling: cProfile"""
    # কেন: program-এর কোন function সময় নিচ্ছে তা শনাক্ত; optimization অনুমান নয়,
    # measurement ভিত্তিক করুন.
    # Terminal command:
    # python -m cProfile -s cumulative your_script.py
    # অথবা:
    # import cProfile
    # cProfile.run("sum(range(100000))")

def supplement_demo_030():
    """৩০. unittest—test structure"""
    # কেন: regression testing; change করার পর আগের behaviour ভাঙছে কি না যাচাই.
    import unittest
    class CalculatorTests(unittest.TestCase):
        def test_add(self):
            self.assertEqual(2 + 3, 5)
        def test_truth(self):
            self.assertTrue(True)
    # Run this file with unittest runner in real project context.
    # if __name__ == "__main__": unittest.main()

def supplement_demo_031():
    """৩১. pytest—concepts"""
    # কেন: concise tests, fixtures, parametrization, plugins. Third-party package:
    # python -m pip install pytest.
    # pytest convention: test_*.py; test_... functions.
    # Example in a separate test file:
    # def test_add(): assert add(2, 3) == 5
    # pytest fixtures, @pytest.mark.parametrize, tmp_path, monkeypatch.

def supplement_demo_032():
    """৩২. mocking—concepts"""
    # কেন: test-এর সময় external API, clock, file, service-এর dependency নিয়ন্ত্রণ
    # বা substitute করা. unittest.mock-এর Mock, patch, MagicMock.
    from unittest.mock import Mock
    service = Mock()
    service.return_value = "fake result"
    print(service(), service.called)

def supplement_demo_033():
    """৩৩. argparse subcommands, flags"""
    # কেন: CLI-কে maintainable করতে options, required values, subcommands, help
    # ও validation তৈরি করা.
    # Pattern (standalone script):
    # parser = argparse.ArgumentParser()
    # sub = parser.add_subparsers(dest="command", required=True)
    # run_parser = sub.add_parser("run"); run_parser.add_argument("--name")
    # args = parser.parse_args()
    # python script.py run --name Imran

def supplement_demo_034():
    """৩৪. Environment variables"""
    # কেন: secrets ও environment-specific configuration source code থেকে আলাদা রাখা.
    import os
    # Set environment variable in shell, then:
    print(os.getenv("APP_MODE", "development"))
    # Never print or commit secret values.

def supplement_demo_035():
    """৩৫. pathlib—more operations"""
    # কেন: cross-platform file paths ও filesystem operations-এ string path-এর চেয়ে
    # object-oriented সুবিধা.
    from pathlib import Path
    p = Path("folder") / "file.txt"
    print(p.parts, p.suffix, p.stem, p.with_suffix(".csv"))
    # Path.glob, rglob, mkdir, exists, is_file, is_dir, read_text, write_text

def supplement_demo_036():
    """৩৬. tempfile"""
    # কেন: tests/temporary processing-এর জন্য temporary file বা directory; cleanup
    # সহ safe lifecycle.
    import tempfile
    with tempfile.TemporaryDirectory() as folder:
        print(folder)  # block শেষে directory cleanup

def supplement_demo_037():
    """৩৭. shutil"""
    # কেন: high-level file/folder copying, moving, archiving operations.
    # shutil.copy, copy2, copytree, move, rmtree, make_archive
    # Destructive operations (rmtree) ব্যবহার করার আগে path verify করুন.

def supplement_demo_038():
    """৩৮. platform ও sys বিস্তারিত"""
    # কেন: runtime/interpreter/platform তথ্য; environment-aware script লিখতে.
    import platform, sys
    print(platform.python_version(), platform.system(), platform.machine())
    print(sys.executable, sys.argv, sys.path[:2])

def supplement_demo_039():
    """৩৯. importlib ও import discovery"""
    # কেন: dynamic import/plugin architecture; normal imports preferred.
    import importlib
    # module = importlib.import_module("math")
    # importlib.reload(module) development context-এ; state side effects সতর্কতা.

def supplement_demo_040():
    """৪০. logging—advanced pattern"""
    # কেন: console/file logging, multiple severity levels, logger hierarchy, exception
    # traceback. print-based debugging-এর বদলে application logging.
    import logging
    logger = logging.getLogger("app")
    # Configure handlers/formatters centrally in application entry point.
    # logger.info("event")
    # logger.exception("unexpected error") inside except block.

def supplement_demo_041():
    """৪১. Context manager custom class"""
    # কেন: resource acquire/release (file, lock, connection) lifecycle reliably
    # manage করা. __exit__ exception suppress করবে কি না return দিয়ে নির্ধারণ.
    class Resource:
        def __enter__(self):
            print("acquire")
            return self
        def __exit__(self, exc_type, exc, tb):
            print("release")
            return False  # exception suppress নয়
    with Resource():
        print("inside")

def supplement_demo_042():
    """৪২. Async context manager"""
    # কেন: async resource acquire/release; asynchronous file/network/service
    # operations-এর lifecycle.
    # async def methods: __aenter__, __aexit__
    # async with resource: ...

def supplement_demo_043():
    """৪৩. asyncio—gather, task, timeout, queue"""
    # কেন: concurrent I/O operations manage করতে. Awaitable/task lifecycle বুঝুন;
    # blocking function event loop আটকে দিতে পারে.
    import asyncio
    async def task_demo():
        async def work(delay):
            await asyncio.sleep(delay)
            return delay
        results = await asyncio.gather(work(0.01), work(0.02))
        return results
    # In standalone script: asyncio.run(task_demo())

def supplement_demo_044():
    """৪৪. concurrent.futures"""
    # কেন: ThreadPoolExecutor/ProcessPoolExecutor-এর সহজ task submission ও Future
    # interface; I/O এবং CPU workload আলাদা বিবেচনা.
    # from concurrent.futures import ThreadPoolExecutor
    # with ThreadPoolExecutor() as pool:
    #     future = pool.submit(pow, 2, 10)
    #     print(future.result())

def supplement_demo_045():
    """৪৫. socket-এর fundamental demo (loopback-only conceptual)"""
    # কেন: client/server network fundamentals. এই notes-এ live socket bind/connect
    # করা হচ্ছে না; port/network operation আলাদা practice-এ করুন.
    # socket.socket(AF_INET, SOCK_STREAM)
    # Server: bind -> listen -> accept -> recv/send -> close
    # Client: connect -> send/recv -> close
    # Learn TCP vs UDP, ports, DNS, timeout, framing, TLS.

def supplement_demo_046():
    """৪৬. HTTP concepts & status codes"""
    # কেন: API/web communication বুঝতে. status code, headers, methods, timeout,
    # JSON, retry strategy ও error handling গুরুত্বপূর্ণ.
    # 2xx success; 3xx redirect; 4xx client error; 5xx server error.
    # GET retrieve, POST create/submit, PUT replace, PATCH partial update, DELETE.
    # Use a trusted HTTP client and explicit timeout.

def supplement_demo_047():
    """৪৭. SQL parameters and transactions"""
    # কেন: SQL injection রোধ, atomic changes. Transaction-এর commit/rollback semantics
    # ও database constraints বোঝা দরকার.
    # sqlite3 cursor.execute("... WHERE id=?", (id_value,))
    # BEGIN/commit/rollback; constraints, indexes, joins, foreign keys.

def supplement_demo_048():
    """৪৮. Pandas practical starter"""
    # কেন: tabular data cleaning/analysis. pandas third-party; venv-এ install করুন.
    # এই section optional library, standard Python নয়.
    # import pandas as pd
    # df = pd.read_csv("data.csv")
    # df.head(); df.info(); df.describe()
    # df.isna().sum(); df.duplicated().sum()
    # df.groupby("category")["value"].mean()

def supplement_demo_049():
    """৪৯. NumPy practical starter"""
    # কেন: array computation, vectorization, numerical analysis. NumPy third-party.
    # import numpy as np
    # arr = np.array([1, 2, 3])
    # arr.shape; arr.dtype; arr.mean(); arr * 2

def supplement_demo_050():
    """৫০. Matplotlib practical starter"""
    # কেন: data visualization. Matplotlib third-party; chart-এ labels, units, title,
    # scale, context এবং honest axes গুরুত্বপূর্ণ.
    # import matplotlib.pyplot as plt
    # plt.plot([1,2,3], [2,4,6])
    # plt.xlabel("x"); plt.ylabel("y"); plt.title("Example")
    # plt.show()

def supplement_demo_051():
    """৫১. Web framework concepts"""
    # কেন: server-side applications, routes, request validation, templates, middleware,
    # authentication, deployment. Framework শেখার আগে HTTP basics.
    # Flask: routes, request, response, templates
    # Django: ORM, views, urls, admin, middleware
    # FastAPI: typed endpoints, validation, docs, async support

def supplement_demo_052():
    """৫২. Web scraping—conceptual workflow"""
    # কেন: public web page থেকে data extraction; website terms, robots policy,
    # rate limits, privacy এবং copyright সম্মান করুন.
    # requests/httpx -> response HTML -> BeautifulSoup parse -> structured records
    # Prefer official APIs when available; avoid bypassing authentication/access controls.

def supplement_demo_053():
    """৫৩. Tkinter GUI concepts"""
    # কেন: desktop GUI. Widget, layout manager, event binding, callback, mainloop
    # বোঝা প্রয়োজন.
    # import tkinter as tk
    # root = tk.Tk()
    # label = tk.Label(root, text="Hello"); label.pack()
    # root.mainloop()

def supplement_demo_054():
    """৫৪. Packaging & pyproject.toml concepts"""
    # কেন: package metadata, dependency, build configuration, tools settings,
    # distribution. Python packaging evolve করে; current packaging guide দেখুন.
    # pyproject.toml: [project], dependencies, [build-system], tool configs.
    # src layout, package discovery, editable install, wheel/sdist.

def supplement_demo_055():
    """৫৫. Code quality tools"""
    # কেন: style, static analysis, formatting, type checking. Tools optional and
    # third-party: Ruff, Black, mypy, pyright, pre-commit.
    # python -m pip install ruff
    # ruff check .
    # ruff format .
    # type checking tools help detect possible issues, not runtime guarantees.

def supplement_demo_056():
    """৫৬. Git workflow"""
    # কেন: version control, collaboration, rollback. Python শেখার পাশাপাশি project
    # history রাখুন; secrets commit করবেন না.
    # git init
    # git status
    # git add .
    # git commit -m "message"
    # git branch; git switch; git merge; git pull; git push

def supplement_demo_057():
    """৫৭. Security essentials"""
    # কেন: input validation, secret management, dependency safety, SQL injection,
    # unsafe deserialization, shell injection, permissions, HTTPS.
    # eval/exec user input: avoid
    # pickle untrusted input: avoid
    # shell=True with untrusted input: avoid
    # SQL string concatenation: avoid
    # Keep dependencies updated; least privilege; secret management.

def supplement_demo_058():
    """৫৮. Python gotchas: equality, identity, chained comparisons"""
    # কেন: subtle logic bugs এড়াতে. == values compare; is object identity compare.
    # Chained comparison evaluates like mathematical range comparisons.
    a = [1]
    b = [1]
    print(a == b, a is b)
    x = 5
    print(1 < x < 10)

def supplement_demo_059():
    """৫৯. Python gotchas: floating point"""
    # কেন: binary representation-এ কিছু decimal fraction exact নয়. approximate comparison
    # বা Decimal ব্যবহার করুন domain অনুযায়ী.
    print(0.1 + 0.2)
    import math
    print(math.isclose(0.1 + 0.2, 0.3))

def supplement_demo_060():
    """৬০. Python gotchas: loop variable & closures"""
    # কেন: closure loop variable late-binding behavior-এর কারণে প্রত্যাশিত ফল
    # নাও দিতে পারে. default capture বা factory function ব্যবহার করা যায়.
    funcs = [lambda x, i=i: x+i for i in range(3)]
    print([f(10) for f in funcs])

def supplement_demo_061():
    """৬১. Python gotchas: list multiplication aliasing"""
    # কেন: nested list multiplication একই inner list reference পুনরাবৃত্তি করে.
    # 2D matrix initialize করতে comprehension ব্যবহার করুন.
    bad = [[0]*3]*2
    bad[0][0] = 9
    print(bad)  # একই inner list aliasing
    good = [[0]*3 for _ in range(2)]
    good[0][0] = 9
    print(good)

def supplement_demo_062():
    """৬২. Python gotchas: dictionary keys & hashability"""
    # কেন: dict/set key hashable হতে হয়. mutable list সাধারণত key হতে পারে না;
    # immutable tuple (hashable contents থাকলে) key হতে পারে.
    mapping = {(1, 2): "point"}
    print(mapping[(1, 2)])
    # mapping[[1,2]] = "invalid"  # TypeError

def supplement_demo_063():
    """৬৩. Python gotchas: generator exhaustion"""
    # কেন: generator iterator একবার consume হলে আবার শুরু হয় না. প্রয়োজন হলে নতুন
    # generator তৈরি বা data materialize করুন.
    g = (x for x in range(3))
    print(list(g))
    print(list(g))

def supplement_demo_064():
    """৬৪. Python gotchas: exceptions & finally"""
    # কেন: finally cleanup-এর জন্য. finally-তে return দিলে পূর্বের return/exception
    # override হতে পারে; এ আচরণ avoid করা উচিত.
    def example():
        try:
            return "try"
        finally:
            print("cleanup")
    print(example())

def supplement_demo_065():
    """৬৫. Python standard library directory map"""
    # এটি Standard Library-র broad index—সব module শেখা প্রয়োজন নেই; প্রয়োজন অনুসারে
    # documentation দেখুন. Built-in modules ও standard library version-dependent.
    # Text: string, re, difflib, textwrap, unicodedata, codecs
    # Numeric: math, cmath, decimal, fractions, statistics, random
    # Dates: datetime, time, calendar, zoneinfo
    # Data: json, csv, pickle, sqlite3, dbm, shelve, xml
    # Files: pathlib, os, shutil, tempfile, glob, fnmatch
    # Compression: gzip, bz2, lzma, zipfile, tarfile
    # Collections/iteration: collections, itertools, functools, heapq, bisect
    # Networking: socket, ssl, ipaddress, urllib, http
    # Concurrency: threading, multiprocessing, concurrent.futures, asyncio, queue
    # Security: hashlib, hmac, secrets, ssl
    # CLI: argparse, getopt, cmd, shlex
    # Debug/testing: unittest, doctest, pdb, cProfile, profile, trace, timeit
    # Introspection: inspect, dis, ast, sys, gc, tracemalloc
    # Misc: logging, warnings, contextlib, enum, typing, dataclasses, abc

def supplement_demo_066():
    """৬৬. Built-in methods—method reference checklist"""
    # Built-in types-এর method অনেক। নিচে method names checklist রাখা হয়েছে; প্রতিটি
    # method-এর বিস্তারিত examples আগের main notes এবং Python documentation-এর সংশ্লিষ্ট
    # type reference-এ আছে. Version-specific additions বদলাতে পারে.
    # str: capitalize, casefold, center, count, encode, endswith, expandtabs, find,
    # format, format_map, index, isalnum, isalpha, isascii, isdecimal, isdigit,
    # isidentifier, islower, isnumeric, isprintable, isspace, istitle, isupper,
    # join, ljust, lower, lstrip, maketrans, partition, removeprefix, removesuffix,
    # replace, rfind, rindex, rjust, rpartition, rsplit, rstrip, split, splitlines,
    # startswith, strip, swapcase, title, translate, upper, zfill
    # list: append, clear, copy, count, extend, index, insert, pop, remove, reverse, sort
    # tuple: count, index
    # set: add, clear, copy, difference, difference_update, discard, intersection,
    # intersection_update, isdisjoint, issubset, issuperset, pop, remove, symmetric_difference,
    # symmetric_difference_update, union, update
    # dict: clear, copy, fromkeys, get, items, keys, pop, popitem, setdefault,
    # update, values
    # bytes/bytearray: methods similar to string bytes operations, decode for bytes,
    # mutable operations for bytearray

def supplement_demo_067():
    """৬৭. Built-in type operation checklist"""
    # Built-in types-এর behavior জানার জন্য operator, constructors, conversion, iteration,
    # comparison, representation এবং method set ধরে practice করুন.
    # Numeric: int, float, complex, bool; arithmetic, comparison, bitwise, conversions
    # Sequence: str, list, tuple, range; index, slice, iterate, membership, concatenation
    # Mapping: dict; key lookup, iteration, views, update, merge
    # Set: set, frozenset; set algebra, membership
    # Binary: bytes, bytearray, memoryview
    # Special: None, Ellipsis (...), NotImplemented, type, object

def supplement_demo_068():
    """৬৮. Exceptions—common hierarchy checklist"""
    # কেন: exception type অনুযায়ী recover/handle করা. Exception hierarchy বোঝা
    # specific catch করতে সাহায্য করে.
    # BaseException -> Exception (normal application errors)
    # Common: ValueError, TypeError, NameError, AttributeError, KeyError, IndexError,
    # ZeroDivisionError, FileNotFoundError, OSError, ImportError, ModuleNotFoundError,
    # RuntimeError, NotImplementedError, AssertionError, StopIteration,
    # TimeoutError, PermissionError, UnicodeError, SyntaxError, MemoryError.
    # KeyboardInterrupt/SystemExit are not ordinary Exception subclasses.

def supplement_demo_069():
    """৬৯. File modes & file object checklist"""
    # কেন: file operation সঠিকভাবে করার জন্য mode, encoding, cursor, buffer, newline,
    # permissions, path, errors বোঝা প্রয়োজন.
    # Modes: r, w, a, x; + variants; b/t; newline; encoding; errors
    # Methods: read, readline, readlines, write, writelines, seek, tell, flush, close
    # Attributes: closed, mode, name; context manager closes automatically

def supplement_demo_070():
    """৭০. Practice ladder—supplemental"""
    # এই exercise-গুলো দিয়ে concepts apply করুন. Solution না দেখে implementation করুন.
    # 1. Validate email-like input with regex (not a full standards validator).
    # 2. Count word frequency using Counter.
    # 3. Implement stack & queue APIs.
    # 4. Implement binary search lower/upper bounds.
    # 5. Build BFS/DFS for graph.
    # 6. Build a simple CLI calculator with argparse.
    # 7. Read CSV and produce summary report.
    # 8. SQLite CRUD menu application.
    # 9. JSON-based contacts manager.
    # 10. Test a module with unittest/pytest.
    # 11. Profile an intentionally slow algorithm.
    # 12. Async fetch conceptually (practice against allowed endpoint).
    # 13. Build a file organizer (dry-run first).
    # 14. Create virtual environment and requirements.
    # 15. Package a small module with pyproject.toml.


def main():
    """Choose supplemental sections to run."""
    # supplement_demo_001()  # ১. match-case (Structural Pattern Matching)
    # supplement_demo_002()  # ২. Walrus operator (:=)
    # supplement_demo_003()  # ৩. Built-in Functions—Complete catalogue (Python 3.x)
    # supplement_demo_004()  # ৪. Built-ins—Function by function explanation
    # supplement_demo_005()  # ৫. Truthiness, bool rules, and custom truth value
    # supplement_demo_006()  # ৬. None, sentinel, and identity
    # supplement_demo_007()  # ৭. Mutable default argument—pitfall ও safe pattern
    # supplement_demo_008()  # ৮. Function signature, inspect, annotations
    # supplement_demo_009()  # ৯. First-class function, higher-order function
    # supplement_demo_010()  # ১০. Function positional-only ও keyword-only
    # supplement_demo_011()  # ১১. String formatting—format specifier guide
    # supplement_demo_012()  # ১২. Unicode, encoding, normalization
    # supplement_demo_013()  # ১৩. bytes, bytearray, memoryview
    # supplement_demo_014()  # ১৪. Decimal—financial precision
    # supplement_demo_015()  # ১৫. Fraction—rational numbers
    # supplement_demo_016()  # ১৬. Heap / priority queue: heapq
    # supplement_demo_017()  # ১৭. bisect—sorted list insertion/search
    # supplement_demo_018()  # ১৮. array module
    # supplement_demo_019()  # ১৯. weakref
    # supplement_demo_020()  # ২০. itertools—আরও advanced patterns
    # supplement_demo_021()  # ২১. collections—আরও advanced patterns
    # supplement_demo_022()  # ২২. Mapping unpacking, merge, views
    # supplement_demo_023()  # ২৩. sorting-এর key, stable sort, custom order
    # supplement_demo_024()  # ২৪. Binary search variations
    # supplement_demo_025()  # ২৫. Sorting algorithms practice (selection / insertion)
    # supplement_demo_026()  # ২৬. BFS ও DFS—Graph traversal
    # supplement_demo_027()  # ২৭. Dynamic programming starter
    # supplement_demo_028()  # ২৮. Time complexity measuring: timeit
    # supplement_demo_029()  # ২৯. Profiling: cProfile
    # supplement_demo_030()  # ৩০. unittest—test structure
    # supplement_demo_031()  # ৩১. pytest—concepts
    # supplement_demo_032()  # ৩২. mocking—concepts
    # supplement_demo_033()  # ৩৩. argparse subcommands, flags
    # supplement_demo_034()  # ৩৪. Environment variables
    # supplement_demo_035()  # ৩৫. pathlib—more operations
    # supplement_demo_036()  # ৩৬. tempfile
    # supplement_demo_037()  # ৩৭. shutil
    # supplement_demo_038()  # ৩৮. platform ও sys বিস্তারিত
    # supplement_demo_039()  # ৩৯. importlib ও import discovery
    # supplement_demo_040()  # ৪০. logging—advanced pattern
    # supplement_demo_041()  # ৪১. Context manager custom class
    # supplement_demo_042()  # ৪২. Async context manager
    # supplement_demo_043()  # ৪৩. asyncio—gather, task, timeout, queue
    # supplement_demo_044()  # ৪৪. concurrent.futures
    # supplement_demo_045()  # ৪৫. socket-এর fundamental demo (loopback-only conceptual)
    # supplement_demo_046()  # ৪৬. HTTP concepts & status codes
    # supplement_demo_047()  # ৪৭. SQL parameters and transactions
    # supplement_demo_048()  # ৪৮. Pandas practical starter
    # supplement_demo_049()  # ৪৯. NumPy practical starter
    # supplement_demo_050()  # ৫০. Matplotlib practical starter
    # supplement_demo_051()  # ৫১. Web framework concepts
    # supplement_demo_052()  # ৫২. Web scraping—conceptual workflow
    # supplement_demo_053()  # ৫৩. Tkinter GUI concepts
    # supplement_demo_054()  # ৫৪. Packaging & pyproject.toml concepts
    # supplement_demo_055()  # ৫৫. Code quality tools
    # supplement_demo_056()  # ৫৬. Git workflow
    # supplement_demo_057()  # ৫৭. Security essentials
    # supplement_demo_058()  # ৫৮. Python gotchas: equality, identity, chained comparisons
    # supplement_demo_059()  # ৫৯. Python gotchas: floating point
    # supplement_demo_060()  # ৬০. Python gotchas: loop variable & closures
    # supplement_demo_061()  # ৬১. Python gotchas: list multiplication aliasing
    # supplement_demo_062()  # ৬২. Python gotchas: dictionary keys & hashability
    # supplement_demo_063()  # ৬৩. Python gotchas: generator exhaustion
    # supplement_demo_064()  # ৬৪. Python gotchas: exceptions & finally
    # supplement_demo_065()  # ৬৫. Python standard library directory map
    # supplement_demo_066()  # ৬৬. Built-in methods—method reference checklist
    # supplement_demo_067()  # ৬৭. Built-in type operation checklist
    # supplement_demo_068()  # ৬৮. Exceptions—common hierarchy checklist
    # supplement_demo_069()  # ৬৯. File modes & file object checklist
    # supplement_demo_070()  # ৭০. Practice ladder—supplemental

if __name__ == '__main__':
    main()
