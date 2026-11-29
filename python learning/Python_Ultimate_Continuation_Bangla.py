# Python Ultimate Continuation — Bangla annotated reference
# আগের Master Notes ও Supplement-এর ধারাবাহিকতা।
# Sections are independent demos; run by uncommenting in main.


# ======================================================================
# Section 001: Built-in functions — complete practical catalogue
# ======================================================================
# Python built-in functions (Python 3)
# প্রতিটি function-এর কাজ ও ছোট উদাহরণ।
# abs: absolute value; all/any: iterable-এর truth test
print(abs(-7), all([True, 1]), any([0, False, 3]))
# ascii: non-ASCII escape; bin/hex/oct: number format
print(ascii("বাংলা"), bin(10), hex(16), oct(8))
# breakpoint: debugger শুরু (নিজে uncomment করুন)
# breakpoint()
# callable: object call করা যায় কি না; chr/ord: Unicode
print(callable(print), chr(65), ord("A"))
# compile/eval/exec: code compile/run; untrusted code-এ কখনো ব্যবহার করবেন না
# code = compile("2+3", "<demo>", "eval"); print(eval(code))
# complex: complex number
print(complex(2, 3))
# delattr/getattr/hasattr/setattr: attribute operations
class A: pass
a=A(); setattr(a,"x",5); print(getattr(a,"x"),hasattr(a,"x")); delattr(a,"x")
# dict: dictionary; dir: attributes; divmod: quotient/remainder
print(dict(a=1), "abs" in dir(__builtins__), divmod(9,2))
# enumerate: index+value; filter: filter; float: floating-point
print(list(enumerate("abc")), list(filter(lambda x:x>2,[1,3,4])), float("2.5"))
# format: formatting; frozenset: immutable set
print(format(12,"04d"), frozenset([1,2]))
# hash: hash value; help: documentation; id: identity
print(hash("abc"), id(a)); # help(str) ব্যবহার করুন
# input: user input; int: integer; isinstance/issubclass
print(int("12"), isinstance(1,int), issubclass(bool,int))
# iter/next: iterator; len: size
it=iter([1,2]); print(next(it),next(it),len("abc"))
# list/locals/globals: container/scope
print(list("xy"), len(locals()), len(globals()))
# map: apply function; max/min: extremes
print(list(map(str,[1,2])), max(1,3), min(1,3))
# memoryview: buffer view; object: base object
print(memoryview(b"abc")[0], object())
# pow: power; property: property decorator; range: sequence
print(pow(2,3), list(range(3)))
# repr/reversed/round
print(repr("a\n"), list(reversed([1,2])), round(2.345,2))
# set/slice/sorted/staticmethod/str/sum/super
print(set([1,1]), [1,2,3][slice(1,None)], sorted([3,1]), str(5), sum([1,2]))
# tuple/type/vars/zip
print(tuple("ab"), type(5), vars(a), list(zip([1,2],[3,4])))
# __import__ is low-level import; prefer import statement

# ======================================================================
# Section 002: Built-in type methods — str
# ======================================================================
s="hello world"
# case conversion
print(s.capitalize(), s.title(), s.upper(), s.lower(), s.casefold(), s.swapcase())
# trimming and padding
print("  x  ".strip(), "  x".lstrip(), "x  ".rstrip(), "7".zfill(3))
print("x".center(5,"-"), "x".ljust(3), "x".rjust(3))
# search / count / replace
print(s.find("world"), s.index("world"), s.count("l"), s.replace("l","L"))
# starts/ends, partition, split
print(s.startswith("hello"), s.endswith("world"), s.partition(" "), s.split(), "a,b".split(","))
# join, translate, maketrans
print("-".join(["a","b"]), "abc".translate(str.maketrans("a","x")))
# checks
print("abc".isalpha(), "123".isdigit(), "12".isdecimal(), "abc123".isalnum())
print("ABC".isupper(), "abc".islower(), "Hello World".istitle(), " ".isspace())
# encoding
print("hello".encode("utf-8"))

# ======================================================================
# Section 003: Built-in type methods — list
# ======================================================================
x=[3,1,2]
x.append(4); x.extend([5,6]); x.insert(0,0)
print(x)
x.remove(3); popped=x.pop(); print(x,popped)
x.sort(); x.sort(reverse=True); print(x)
x.reverse(); print(x)
print(x.copy()); x.clear(); print(x)

# ======================================================================
# Section 004: Built-in type methods — dict
# ======================================================================
d={"a":1,"b":2}
print(d.get("missing",0), d.keys(), d.values(), d.items())
print(d.pop("a"), d.popitem())
d.update({"c":3}); print(d)
print(d.setdefault("d",4)); print(d)
print(dict.fromkeys(["x","y"],0))

# ======================================================================
# Section 005: Built-in type methods — set
# ======================================================================
a={1,2,3}; b={3,4,5}
print(a.union(b), a.intersection(b), a.difference(b), a.symmetric_difference(b))
print(a|b,a&b,a-b,a^b)
a.add(4); a.update([5,6]); a.discard(99); print(a)
print(a.issubset(b),a.issuperset(b),a.isdisjoint({8}))
a.remove(1); a.pop(); print(a); a.clear()
# frozenset immutable counterpart

# ======================================================================
# Section 006: Built-in type methods — tuple and bytes
# ======================================================================
t=(1,2,1); print(t.count(1),t.index(2))
b=b"hello"; print(b.capitalize(),b.find(b"l"),b.count(b"l"),b.decode())
# bytes/bytearray similar text methods, bytearray is mutable
ba=bytearray(b"abc"); ba.append(100); print(ba)

# ======================================================================
# Section 007: Exceptions — hierarchy overview and examples
# ======================================================================
# Common exceptions: BaseException -> Exception -> subclasses.
# ValueError, TypeError, IndexError, KeyError, AttributeError, NameError,
# ZeroDivisionError, FileNotFoundError, ImportError, RuntimeError, AssertionError.
try:
    int("not-number")
except ValueError as e:
    print("Handled:", e)
# Custom exception
class AppError(Exception): pass
try: raise AppError("custom")
except AppError as e: print(e)

# ======================================================================
# Section 008: Advanced OOP: descriptor
# ======================================================================
# descriptor object attribute access নিয়ন্ত্রণ করতে পারে
class Positive:
    def __set_name__(self, owner, name): self.name=name
    def __get__(self,obj,owner):
        if obj is None: return self
        return obj.__dict__.get(self.name)
    def __set__(self,obj,value):
        if value <= 0: raise ValueError("positive value required")
        obj.__dict__[self.name]=value
class Product:
    price=Positive()
p=Product(); p.price=10; print(p.price)

# ======================================================================
# Section 009: Advanced OOP: abstract classes and protocols
# ======================================================================
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self): pass
class Square(Shape):
    def __init__(self,side): self.side=side
    def area(self): return self.side**2
print(Square(4).area())
# Protocol (structural typing) from typing
from typing import Protocol
class HasArea(Protocol):
    def area(self)->float: ...

# ======================================================================
# Section 010: Advanced OOP: dataclasses and slots
# ======================================================================
from dataclasses import dataclass
@dataclass(slots=True)
class Point:
    x:int
    y:int
    def distance_squared(self): return self.x*self.x+self.y*self.y
print(Point(2,3), Point(2,3).distance_squared())

# ======================================================================
# Section 011: Advanced OOP: MRO and cooperative super
# ======================================================================
class A:
    def run(self): print("A")
class B(A):
    def run(self): print("B"); super().run()
class C(B):
    def run(self): print("C"); super().run()
C().run(); print(C.__mro__)

# ======================================================================
# Section 012: Advanced OOP: class and static methods
# ======================================================================
class Demo:
    count=0
    def __init__(self): Demo.count+=1
    @classmethod
    def how_many(cls): return cls.count
    @staticmethod
    def add(a,b): return a+b
Demo(); print(Demo.how_many(),Demo.add(2,3))

# ======================================================================
# Section 013: Advanced OOP: property validation
# ======================================================================
class User:
    def __init__(self,name): self.name=name
    @property
    def name(self): return self._name
    @name.setter
    def name(self,value):
        if not value.strip(): raise ValueError("name cannot be empty")
        self._name=value.strip()
u=User(" Ada "); print(u.name)

# ======================================================================
# Section 014: Memory and object identity
# ======================================================================
# == value comparison; is identity comparison; CPython implementation caveats
a=[1]; b=a; c=[1]
print(a==c,a is c,a is b)
# mutable alias pitfall
grid=[[0]*3]*2; grid[0][0]=9; print(grid) # same inner list
grid2=[[0 for _ in range(3)] for _ in range(2)]

# ======================================================================
# Section 015: Garbage collection and weak references
# ======================================================================
import gc, weakref
class Thing: pass
obj=Thing()
ref=weakref.ref(obj); print(ref() is obj)
del obj; gc.collect(); print(ref())

# ======================================================================
# Section 016: Numerical precision and decimal/fractions
# ======================================================================
from decimal import Decimal
from fractions import Fraction
print(0.1+0.2, Decimal("0.1")+Decimal("0.2"))
print(Fraction(1,3)+Fraction(1,6))

# ======================================================================
# Section 017: Heap priority queue
# ======================================================================
import heapq
h=[]; heapq.heappush(h,4); heapq.heappush(h,1); heapq.heappush(h,3)
print(heapq.heappop(h),h)
print(heapq.nlargest(2,[5,1,8,2]),heapq.nsmallest(2,[5,1,8,2]))

# ======================================================================
# Section 018: Bisect sorted insertion/search
# ======================================================================
import bisect
a=[1,3,5,7]
pos=bisect.bisect_left(a,5); bisect.insort(a,4)
print(pos,a)

# ======================================================================
# Section 019: Array module
# ======================================================================
from array import array
nums=array("i",[1,2,3]); nums.append(4); print(nums, nums.itemsize)

# ======================================================================
# Section 020: Advanced itertools recipes
# ======================================================================
from itertools import accumulate, chain, combinations, permutations, product, groupby, takewhile, dropwhile
print(list(accumulate([1,2,3])))
print(list(chain("ab",[1,2])))
print(list(combinations("ABC",2)),list(permutations("AB")))
print(list(product([0,1],repeat=2)))
print(list(takewhile(lambda x:x<3,[1,2,3,1])))
print(list(dropwhile(lambda x:x<3,[1,2,3,1])))
# groupby requires adjacent same-key items; sort/group accordingly

# ======================================================================
# Section 021: Collections extras
# ======================================================================
from collections import Counter, defaultdict, deque, namedtuple, ChainMap
print(Counter("banana").most_common(2))
dd=defaultdict(list); dd["x"].append(1); print(dd)
q=deque([1,2]); q.appendleft(0); q.rotate(1); print(q)
Person=namedtuple("Person","name age"); print(Person("A",20))
print(dict(ChainMap({"a":1},{"b":2})))

# ======================================================================
# Section 022: Custom sorting and key functions
# ======================================================================
students=[("A",90),("B",75),("C",90)]
print(sorted(students,key=lambda row:(-row[1],row[0])))

# ======================================================================
# Section 023: Binary search
# ======================================================================
def binary_search(items,target):
    lo,hi=0,len(items)-1
    while lo<=hi:
        mid=(lo+hi)//2
        if items[mid]==target: return mid
        if items[mid]<target: lo=mid+1
        else: hi=mid-1
    return -1
print(binary_search([1,3,5,7,9],7))

# ======================================================================
# Section 024: Breadth first search
# ======================================================================
from collections import deque
graph={"A":["B","C"],"B":["D"],"C":["D"],"D":[]}
def bfs(graph,start):
    visited=set(); q=deque([start]); order=[]
    while q:
        node=q.popleft()
        if node in visited: continue
        visited.add(node); order.append(node)
        q.extend(graph.get(node,[]))
    return order
print(bfs(graph,"A"))

# ======================================================================
# Section 025: Depth first search
# ======================================================================
graph={"A":["B","C"],"B":["D"],"C":["D"],"D":[]}
def dfs(graph,start,visited=None):
    if visited is None: visited=set()
    visited.add(start)
    for n in graph.get(start,[]):
        if n not in visited: dfs(graph,n,visited)
    return visited
print(dfs(graph,"A"))

# ======================================================================
# Section 026: Dynamic programming Fibonacci
# ======================================================================
def fib(n):
    dp=[0,1]
    for _ in range(2,n+1): dp.append(dp[-1]+dp[-2])
    return dp[n] if n>=1 else 0
print(fib(10))

# ======================================================================
# Section 027: Testing with unittest
# ======================================================================
import unittest
def add(a,b): return a+b
class TestAdd(unittest.TestCase):
    def test_add(self): self.assertEqual(add(2,3),5)
# Run tests via python -m unittest file.py

# ======================================================================
# Section 028: Mocking overview
# ======================================================================
# unittest.mock দিয়ে dependency / API call mock করে test করা যায়
from unittest.mock import Mock
m=Mock(return_value=42); print(m(),m.called)

# ======================================================================
# Section 029: Profiling and timing
# ======================================================================
import timeit
print(timeit.timeit("sum(range(100))",number=1000))
# cProfile command: python -m cProfile script.py

# ======================================================================
# Section 030: Command line arguments
# ======================================================================
import argparse
parser=argparse.ArgumentParser()
parser.add_argument("--name",default="World")
# args=parser.parse_args(); print(args.name) # CLI program-এ uncomment

# ======================================================================
# Section 031: Environment variables
# ======================================================================
import os
print(os.getenv("PATH") is not None)
# secrets/password/token কখনো code-এ hard-code করবেন না

# ======================================================================
# Section 032: Pathlib
# ======================================================================
from pathlib import Path
p=Path(".")
print(p.resolve(),p.exists(),p.is_dir())

# ======================================================================
# Section 033: Temporary files
# ======================================================================
from tempfile import TemporaryDirectory
with TemporaryDirectory() as d:
    print("temporary directory:",d)
# context block শেষ হলে temporary directory clean হয়

# ======================================================================
# Section 034: Shutil copy and archive
# ======================================================================
import shutil
# shutil.copy(src,dst); shutil.move(src,dst); shutil.make_archive(...)
# বাস্তব file path না জেনে copy/move চালাবেন না।

# ======================================================================
# Section 035: Import system
# ======================================================================
import importlib
mathmod=importlib.import_module("math")
print(mathmod.sqrt(16))

# ======================================================================
# Section 036: Logging
# ======================================================================
import logging
logging.basicConfig(level=logging.INFO)
logging.info("Informational message")
logging.warning("Warning message")

# ======================================================================
# Section 037: Custom context manager
# ======================================================================
from contextlib import contextmanager
@contextmanager
def managed():
    print("enter")
    try: yield
    finally: print("exit")
with managed(): print("inside")

# ======================================================================
# Section 038: Async basics
# ======================================================================
import asyncio
async def task():
    await asyncio.sleep(0)
    return "done"
# asyncio.run(task()) # main program-এ চালান

# ======================================================================
# Section 039: Concurrent futures
# ======================================================================
from concurrent.futures import ThreadPoolExecutor
def square(n): return n*n
# with ThreadPoolExecutor() as ex: print(list(ex.map(square,[1,2,3])))

# ======================================================================
# Section 040: HTTP requests basics
# ======================================================================
# Standard library urllib; third-party requests আলাদা install লাগে।
from urllib.parse import urlencode
print(urlencode({"q":"python basics","page":2}))

# ======================================================================
# Section 041: Socket networking concept
# ======================================================================
# Socket code network endpoint-এ bind/connect করতে পারে।
# শেখার জন্য localhost এবং নিজের service ব্যবহার করুন; external systems অনুমতি ছাড়া test করবেন না।
import socket
print(socket.gethostname())

# ======================================================================
# Section 042: SQL parameterization
# ======================================================================
# sqlite3 placeholders দিয়ে SQL injection ঠেকান
import sqlite3
conn=sqlite3.connect(":memory:")
conn.execute("CREATE TABLE people(name TEXT)")
conn.execute("INSERT INTO people(name) VALUES(?)",("Ada",))
print(conn.execute("SELECT name FROM people WHERE name=?",("Ada",)).fetchall())
conn.close()

# ======================================================================
# Section 043: Pandas starter
# ======================================================================
# pip install pandas
# import pandas as pd
# df=pd.DataFrame({"name":["A","B"],"score":[80,90]})
# print(df.describe(),df.isna().sum())

# ======================================================================
# Section 044: NumPy starter
# ======================================================================
# pip install numpy
# import numpy as np
# a=np.array([1,2,3]); print(a.mean(),a.reshape(3,1))

# ======================================================================
# Section 045: Matplotlib starter
# ======================================================================
# pip install matplotlib
# import matplotlib.pyplot as plt
# plt.plot([1,2,3],[2,4,6]); plt.show()

# ======================================================================
# Section 046: Web framework overview
# ======================================================================
# Flask/FastAPI/Django — third-party frameworks; study routes, request,
# response, validation, authentication, middleware and deployment.

# ======================================================================
# Section 047: Web scraping etiquette
# ======================================================================
# Check site terms, robots guidance, rate limits and permissions.
# Avoid collecting sensitive personal data or bypassing access controls.

# ======================================================================
# Section 048: Tkinter GUI
# ======================================================================
# tkinter is often included with Python desktop installations.
# import tkinter as tk
# root=tk.Tk(); tk.Label(root,text="Hello").pack(); root.mainloop()

# ======================================================================
# Section 049: Packaging
# ======================================================================
# pyproject.toml, package source, README, tests and build metadata.
# python -m pip install -e . installs a local package in editable mode.

# ======================================================================
# Section 050: Security checklist
# ======================================================================
# Validate input, use parameterized SQL, protect secrets, least privilege,
# avoid eval/exec for untrusted data, verify downloads and dependencies.

# ======================================================================
# Section 051: Gotchas: truthiness and equality
# ======================================================================
print(bool([]),bool(""),bool(0),bool(None))
print(1==True, 1 is True) # equality vs identity

# ======================================================================
# Section 052: Gotchas: float
# ======================================================================
print(0.1+0.2==0.3)
# tolerance comparison: math.isclose
import math
print(math.isclose(0.1+0.2,0.3))

# ======================================================================
# Section 053: Gotchas: generator exhaustion
# ======================================================================
g=(x*x for x in range(3))
print(list(g)); print(list(g)) # generator exhausted

# ======================================================================
# Section 054: Gotchas: mutable defaults
# ======================================================================
def safe_append(item,container=None):
    if container is None: container=[]
    container.append(item); return container
print(safe_append(1),safe_append(2))

# ======================================================================
# Section 055: Built-in exception reference list
# ======================================================================
# ArithmeticError, AssertionError, AttributeError, BaseException,
# BlockingIOError, BrokenPipeError, BufferError, BytesWarning,
# ChildProcessError, ConnectionError, EOFError, Exception,
# FileExistsError, FileNotFoundError, FloatingPointError, GeneratorExit,
# ImportError, IndentationError, IndexError, KeyError, KeyboardInterrupt,
# LookupError, MemoryError, NameError, NotImplementedError, OSError,
# OverflowError, PermissionError, RuntimeError, StopIteration,
# SyntaxError, SystemError, SystemExit, TabError, TypeError,
# UnboundLocalError, UnicodeError, ValueError, ZeroDivisionError.

# ======================================================================
# Section 056: Standard library survey
# ======================================================================
# Common modules: pathlib, os, sys, math, statistics, random, secrets,
# datetime, zoneinfo, time, calendar, json, csv, sqlite3, re, collections,
# itertools, functools, operator, typing, dataclasses, enum, abc, contextlib,
# logging, argparse, subprocess, shutil, tempfile, socket, urllib, http,
# ssl, hashlib, hmac, uuid, decimal, fractions, heapq, bisect, array,
# asyncio, threading, multiprocessing, concurrent.futures, unittest, doctest,
# pdb, profile, cProfile, tracemalloc, gc, inspect, importlib, pickle.

# ======================================================================
# Section 057: Method inventory: common types
# ======================================================================
# str: capitalize, casefold, center, count, encode, endswith, expandtabs,
# find, format, format_map, index, isalnum, isalpha, isascii, isdecimal,
# isdigit, isidentifier, islower, isnumeric, isprintable, isspace, istitle,
# isupper, join, ljust, lower, lstrip, maketrans, partition, removeprefix,
# removesuffix, replace, rfind, rindex, rjust, rpartition, rsplit, rstrip,
# split, splitlines, startswith, strip, swapcase, title, translate, upper, zfill.
# list: append, clear, copy, count, extend, index, insert, pop, remove, reverse, sort.
# dict: clear, copy, fromkeys, get, items, keys, pop, popitem, setdefault, update, values.
# set: add, clear, copy, difference, difference_update, discard, intersection,
# intersection_update, isdisjoint, issubset, issuperset, pop, remove,
# symmetric_difference, symmetric_difference_update, union, update.
# tuple: count,index. bytes/bytearray share many string-like methods.

# ======================================================================
# Section 058: Practice challenges
# ======================================================================
# 1. Build contact dictionary CRUD.
# 2. CSV file summary tool.
# 3. Password strength checker (local educational only).
# 4. Expense tracker with SQLite.
# 5. CLI calculator with argparse.
# 6. File organizer using pathlib.
# 7. BFS shortest path.
# 8. Unit tests for calculator.
# 9. Async concurrent downloader (respect permissions/rate limits).
# 10. Pandas EDA report.
# 11. Plot data using Matplotlib.
# 12. Build small Tkinter form.
# 13. Build API client using urllib.
# 14. Package a reusable module.
# 15. Create a logging-enabled application.

# শেখার সুবিধার্থে অংশগুলো আলাদা রাখা হয়েছে; main-এ সব একসাথে চালানো নেই.
