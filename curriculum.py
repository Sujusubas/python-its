"""
Seed curriculum for the Python Data Science ITS.

This file is ONLY used by build_ontology.py to generate the first version of
ontology/python_its.owl. After that, the ontology is the single source of truth:
you can open the .owl file in Protégé, add/edit concepts, exercises, hints and
misconceptions, save it, and the tutor will pick up your changes at runtime.

Domains covered: Core Python, NumPy, pandas, Matplotlib, scikit-learn.
"""

# --------------------------------------------------------------------------
# Libraries (individuals of class Library)
# --------------------------------------------------------------------------
LIBRARIES = {
    "CorePython": {"label": "Core Python", "import_name": "", "version": "3.10+",
                   "doc": "https://docs.python.org/3/tutorial/"},
    "NumPy": {"label": "NumPy", "import_name": "numpy as np", "version": "1.26+",
              "doc": "https://numpy.org/doc/stable/user/absolute_beginners.html"},
    "Pandas": {"label": "pandas", "import_name": "pandas as pd", "version": "2.0+",
               "doc": "https://pandas.pydata.org/docs/user_guide/10min.html"},
    "Matplotlib": {"label": "Matplotlib", "import_name": "matplotlib.pyplot as plt", "version": "3.7+",
                   "doc": "https://matplotlib.org/stable/users/explain/quick_start.html"},
    "ScikitLearn": {"label": "scikit-learn", "import_name": "sklearn", "version": "1.3+",
                    "doc": "https://scikit-learn.org/stable/getting_started.html"},
}

# Library-level dependencies (library requires library)
LIBRARY_DEPENDS = {
    "NumPy": ["CorePython"],
    "Pandas": ["NumPy"],
    "Matplotlib": ["NumPy"],
    "ScikitLearn": ["NumPy", "Pandas"],
}

DIFFICULTY = {"Beginner": 1, "Intermediate": 2, "Advanced": 3}
BLOOM = {"Remember": 1, "Understand": 2, "Apply": 3, "Analyze": 4, "Evaluate": 5, "Create": 6}

# Ontology class for each library's concepts
LIB_CLASS = {
    "CorePython": "PythonConcept",
    "NumPy": "NumPyConcept",
    "Pandas": "PandasConcept",
    "Matplotlib": "MatplotlibConcept",
    "ScikitLearn": "ScikitLearnConcept",
}

# --------------------------------------------------------------------------
# Concepts
#   id: (label, library, difficulty, bloom, prerequisites, minutes, description, explanation, example)
# --------------------------------------------------------------------------
CONCEPTS = {}


def C(cid, label, lib, diff, bloom, prereqs, minutes, desc, explanation, example):
    CONCEPTS[cid] = dict(label=label, library=lib, difficulty=diff, bloom=bloom,
                         prereqs=prereqs, minutes=minutes, description=desc,
                         explanation=explanation.strip(), example=example.strip())


# ---------------- Core Python ----------------
C("Py_Variables", "Variables and data types", "CorePython", "Beginner", "Remember", [], 20,
  "Names, assignment and the built-in types int, float, str and bool.",
  """
A variable is a name that refers to a value. Python is dynamically typed: the type
belongs to the value, not to the name. Use type() to inspect a value's type.
Core scalar types: int (whole numbers), float (decimals), str (text), bool (True/False).
""",
  """
age = 21
gpa = 3.6
name = "Asha"
is_enrolled = True
print(type(gpa))   # <class 'float'>
""")

C("Py_Operators", "Operators and expressions", "CorePython", "Beginner", "Understand", ["Py_Variables"], 20,
  "Arithmetic, comparison and logical operators, including // and %.",
  """
Arithmetic: + - * / (true division) // (floor division) % (remainder) ** (power).
Comparison operators (== != < > <= >=) return bool. Logical operators: and, or, not.
""",
  """
print(7 / 2)    # 3.5
print(7 // 2)   # 3
print(7 % 2)    # 1
print(2 ** 10)  # 1024
print(3 > 2 and 2 > 5)  # False
""")

C("Py_Strings", "Strings and f-strings", "CorePython", "Beginner", "Apply", ["Py_Variables"], 25,
  "String indexing, slicing, methods and formatted string literals.",
  """
Strings are immutable sequences of characters. Index with s[0], slice with s[1:4].
Useful methods: .upper(), .lower(), .strip(), .split(), .replace(), .join().
f-strings embed expressions: f"{name} scored {score:.1f}".
""",
  """
s = "  Data Science  "
clean = s.strip().lower()        # 'data science'
words = clean.split()            # ['data', 'science']
print(f"{len(words)} words")     # 2 words
""")

C("Py_Lists", "Lists", "CorePython", "Beginner", "Apply", ["Py_Variables"], 25,
  "Mutable ordered collections: indexing, slicing, append, sort.",
  """
A list is an ordered, mutable collection: nums = [3, 1, 2].
Methods: append, extend, insert, pop, remove, sort. Built-ins: len, sum, min, max, sorted.
Negative indices count from the end: nums[-1] is the last element.
""",
  """
nums = [3, 1, 2]
nums.append(5)
nums.sort()
print(nums, nums[-1], sum(nums))   # [1, 2, 3, 5] 5 11
""")

C("Py_TuplesSets", "Tuples and sets", "CorePython", "Beginner", "Understand", ["Py_Lists"], 20,
  "Immutable tuples, unpacking, and sets for unique membership.",
  """
Tuples are immutable sequences, often used for fixed records and multiple return values.
Sets store unique, unordered items and support union (|), intersection (&) and difference (-).
""",
  """
point = (3, 4)
x, y = point                  # tuple unpacking
tags = {"ml", "python", "ml"}
print(tags)                   # {'ml', 'python'}
""")

C("Py_Dicts", "Dictionaries", "CorePython", "Beginner", "Apply", ["Py_Lists"], 25,
  "Key-value mappings: lookup, update, iteration, .get().",
  """
A dict maps keys to values: d = {"a": 1}. Look up with d["a"] (KeyError if missing) or
d.get("a", default). Iterate with d.items(). Keys must be hashable (str, int, tuple...).
""",
  """
grades = {"Asha": 88, "Ben": 74}
grades["Chen"] = 91
for name, g in grades.items():
    print(name, g)
print(grades.get("Dev", 0))   # 0
""")

C("Py_Conditionals", "Conditionals (if/elif/else)", "CorePython", "Beginner", "Apply", ["Py_Operators"], 20,
  "Branching with if, elif, else and truthiness.",
  """
Indentation defines blocks. Conditions are evaluated top to bottom; the first True branch runs.
Empty containers, 0, None and "" are falsy.
""",
  """
score = 72
if score >= 80:
    grade = "A"
elif score >= 65:
    grade = "B"
else:
    grade = "C"
""")

C("Py_Loops", "Loops (for/while)", "CorePython", "Beginner", "Apply", ["Py_Conditionals", "Py_Lists"], 30,
  "Iteration with for, while, range, enumerate, break and continue.",
  """
for iterates over any iterable; range(n) gives 0..n-1. enumerate() yields (index, item).
while repeats while a condition is True. break exits a loop; continue skips to the next iteration.
""",
  """
total = 0
for i, x in enumerate([10, 20, 30]):
    total += x
print(total)   # 60
""")

C("Py_Functions", "Functions", "CorePython", "Beginner", "Apply", ["Py_Loops"], 30,
  "Defining functions, parameters, default arguments and return values.",
  """
def defines a function. return sends a value back (a function without return gives None).
Parameters can have defaults: def f(x, scale=2). Keep functions small and single-purpose.
""",
  """
def mean(values):
    return sum(values) / len(values)

print(mean([2, 4, 6]))   # 4.0
""")

C("Py_Comprehensions", "List and dict comprehensions", "CorePython", "Intermediate", "Apply",
  ["Py_Loops", "Py_Dicts"], 25,
  "Concise construction of lists, dicts and sets with optional filters.",
  """
[expr for x in iterable if condition] builds a list in one expression.
{k: v for k, v in pairs} builds a dict. They are usually faster and clearer than append loops.
""",
  """
squares = [x**2 for x in range(6) if x % 2 == 0]   # [0, 4, 16]
lengths = {w: len(w) for w in ["numpy", "pandas"]}
""")

C("Py_Lambda", "Lambda and higher-order functions", "CorePython", "Intermediate", "Understand",
  ["Py_Functions"], 20,
  "Anonymous functions with lambda, used with sorted, map and filter.",
  """
lambda args: expression creates a small anonymous function. Commonly used as the key= argument
to sorted(), or with map()/filter(), and later with pandas .apply().
""",
  """
students = [("Asha", 88), ("Ben", 74)]
by_score = sorted(students, key=lambda s: s[1], reverse=True)
""")

C("Py_Exceptions", "Exception handling", "CorePython", "Intermediate", "Apply", ["Py_Functions"], 25,
  "try/except/else/finally and raising exceptions.",
  """
Wrap risky code in try and handle specific errors in except (e.g. except ValueError).
raise signals an error. Avoid bare except: it hides bugs.
""",
  """
def to_int(s):
    try:
        return int(s)
    except ValueError:
        return None
""")

C("Py_Modules", "Modules and imports", "CorePython", "Beginner", "Remember", ["Py_Functions"], 15,
  "import, from-import, aliases and the standard library.",
  """
import math; from statistics import mean; import numpy as np (aliasing).
Third-party packages are installed with pip and imported the same way.
""",
  """
import math
from statistics import mean
print(math.sqrt(16), mean([1, 2, 3]))
""")

C("Py_FileIO", "File input/output", "CorePython", "Intermediate", "Apply", ["Py_Exceptions", "Py_Strings"], 20,
  "Reading and writing text files with open() and context managers.",
  """
Use with open(path, "w") as f: ... so the file is closed automatically.
Modes: "r" read, "w" write (truncate), "a" append. Read with f.read() or iterate over lines.
""",
  """
with open("notes.txt", "w") as f:
    f.write("hello\\n")
with open("notes.txt") as f:
    lines = f.read().splitlines()
""")

C("Py_OOP", "Classes and objects", "CorePython", "Advanced", "Create", ["Py_Functions", "Py_Dicts"], 40,
  "Defining classes, __init__, attributes and methods.",
  """
A class bundles data (attributes) and behaviour (methods). __init__ initialises a new object;
self refers to the instance. scikit-learn estimators are classes with fit/predict methods.
""",
  """
class Student:
    def __init__(self, name, scores):
        self.name = name
        self.scores = scores
    def average(self):
        return sum(self.scores) / len(self.scores)
""")

# ---------------- NumPy ----------------
C("Np_ArrayCreation", "Creating NumPy arrays", "NumPy", "Beginner", "Apply", ["Py_Lists", "Py_Modules"], 25,
  "np.array, zeros, ones, arange, linspace.",
  """
The ndarray is a fixed-type, n-dimensional array. Create from lists with np.array, or with
np.zeros(shape), np.ones(shape), np.arange(start, stop, step), np.linspace(start, stop, num).
""",
  """
import numpy as np
a = np.array([1, 2, 3])
z = np.zeros((2, 3))
r = np.arange(0, 10, 2)       # [0 2 4 6 8]
l = np.linspace(0, 1, 5)      # [0. .25 .5 .75 1.]
""")

C("Np_Attributes", "Array attributes (shape, dtype, ndim)", "NumPy", "Beginner", "Remember", ["Np_ArrayCreation"], 15,
  "Inspecting shape, ndim, size and dtype.",
  """
a.shape is a tuple of dimension sizes, a.ndim the number of dimensions, a.size the number of
elements and a.dtype the element type. Use astype() to convert dtypes.
""",
  """
m = np.zeros((3, 4))
print(m.shape, m.ndim, m.size, m.dtype)   # (3, 4) 2 12 float64
""")

C("Np_Indexing", "Indexing and slicing arrays", "NumPy", "Beginner", "Apply", ["Np_Attributes"], 30,
  "Element, row, column and slice access on 1-D and 2-D arrays.",
  """
For 2-D arrays use m[row, col]. m[0] is the first row, m[:, 0] the first column, m[1:3, ::2]
a sub-block. Slices are VIEWS: modifying them changes the original. Use .copy() to avoid that.
""",
  """
m = np.arange(12).reshape(3, 4)
print(m[1, 2])     # 6
print(m[:, 0])     # [0 4 8]
""")

C("Np_Vectorization", "Vectorized operations and ufuncs", "NumPy", "Intermediate", "Apply", ["Np_Indexing"], 25,
  "Element-wise arithmetic and universal functions without Python loops.",
  """
Arithmetic on arrays is element-wise: a * 2, a + b, np.sqrt(a), np.exp(a).
Vectorized code is much faster than Python loops because the loop runs in compiled C.
""",
  """
prices = np.array([10.0, 20.0, 30.0])
with_tax = prices * 1.13
print(np.round(with_tax, 2))
""")

C("Np_Aggregation", "Aggregations and axis", "NumPy", "Intermediate", "Apply", ["Np_Vectorization"], 25,
  "sum, mean, std, min, max, argmax along an axis.",
  """
Aggregates reduce arrays: a.sum(), a.mean(), a.std(), a.max(), a.argmax().
axis=0 collapses rows (one result per column); axis=1 collapses columns (one result per row).
""",
  """
scores = np.array([[80, 90], [70, 60], [95, 85]])
print(scores.mean(axis=0))   # per-subject mean: [81.67 78.33]
print(scores.mean(axis=1))   # per-student mean
""")

C("Np_Broadcasting", "Broadcasting", "NumPy", "Advanced", "Analyze", ["Np_Aggregation"], 30,
  "Rules for operating on arrays of different shapes.",
  """
Shapes are compared from the right; two dimensions are compatible if equal or one of them is 1.
Example: (3, 2) - (2,) works (subtract a row from every row). (3, 2) - (3,) fails; use (3, 1).
""",
  """
X = np.array([[1., 2.], [3., 4.], [5., 6.]])
X_centered = X - X.mean(axis=0)          # (3,2) - (2,)
row_norm = X / X.sum(axis=1, keepdims=True)   # (3,2) / (3,1)
""")

C("Np_Reshape", "Reshaping and stacking", "NumPy", "Intermediate", "Apply", ["Np_Attributes"], 20,
  "reshape, ravel, transpose, concatenate, vstack, hstack.",
  """
reshape changes shape without changing data (sizes must match; -1 means infer).
.T transposes. np.concatenate / np.vstack / np.hstack join arrays.
""",
  """
a = np.arange(6)
b = a.reshape(2, -1)     # shape (2, 3)
c = np.vstack([b, b])    # shape (4, 3)
""")

C("Np_BooleanMask", "Boolean masking and filtering", "NumPy", "Intermediate", "Apply", ["Np_Indexing", "Py_Operators"], 25,
  "Selecting elements with boolean conditions and np.where.",
  """
Comparisons on arrays give boolean arrays. Use them to filter: a[a > 0].
Combine conditions with & and | (not and/or) and wrap each in parentheses.
np.where(cond, x, y) picks element-wise.
""",
  """
a = np.array([-2, 5, 0, 8])
print(a[(a > 0) & (a < 8)])           # [5]
print(np.where(a < 0, 0, a))          # [0 5 0 8]
""")

C("Np_Random", "Random numbers", "NumPy", "Intermediate", "Apply", ["Np_ArrayCreation"], 15,
  "Reproducible random sampling with np.random.default_rng.",
  """
rng = np.random.default_rng(seed) creates a generator. Use rng.integers, rng.random,
rng.normal, rng.choice. A fixed seed makes results reproducible.
""",
  """
rng = np.random.default_rng(42)
sample = rng.normal(loc=0, scale=1, size=5)
""")

C("Np_LinearAlgebra", "Linear algebra", "NumPy", "Advanced", "Apply", ["Np_Broadcasting", "Np_Reshape"], 30,
  "Matrix multiplication (@), dot products, inverse and solving systems.",
  """
@ (or np.dot / np.matmul) is matrix multiplication; * is element-wise.
np.linalg.inv, np.linalg.solve(A, b), np.linalg.norm. Inner dimensions must match: (m,n)@(n,p).
""",
  """
A = np.array([[2., 1.], [1., 3.]])
b = np.array([3., 5.])
x = np.linalg.solve(A, b)   # solves A @ x = b
""")

# ---------------- pandas ----------------
C("Pd_Series", "pandas Series", "Pandas", "Beginner", "Understand", ["Np_ArrayCreation", "Py_Dicts"], 20,
  "Labelled one-dimensional arrays.",
  """
A Series is a 1-D array with an index of labels. Create from a list or dict.
It supports vectorized maths like NumPy plus label-based access.
""",
  """
import pandas as pd
s = pd.Series({"Asha": 88, "Ben": 74})
print(s["Asha"], s.mean())
""")

C("Pd_DataFrame", "Creating DataFrames", "Pandas", "Beginner", "Apply", ["Pd_Series"], 25,
  "Building DataFrames and inspecting them with head, info, describe, shape.",
  """
A DataFrame is a table of Series sharing one index. Create from a dict of columns.
Inspect with df.head(), df.info(), df.describe(), df.shape, df.columns, df.dtypes.
""",
  """
df = pd.DataFrame({"name": ["Asha", "Ben"], "score": [88, 74]})
print(df.shape)          # (2, 2)
print(df.describe())
""")

C("Pd_ReadData", "Reading and writing data (CSV)", "Pandas", "Beginner", "Apply", ["Pd_DataFrame", "Py_FileIO"], 20,
  "pd.read_csv, to_csv and common options.",
  """
pd.read_csv(path) loads a CSV into a DataFrame (useful args: sep, usecols, index_col, parse_dates).
df.to_csv(path, index=False) writes one. There are also read_excel, read_json, read_sql.
""",
  """
df.to_csv("scores.csv", index=False)
df2 = pd.read_csv("scores.csv")
""")

C("Pd_Selection", "Selecting data (loc / iloc)", "Pandas", "Intermediate", "Apply", ["Pd_DataFrame", "Np_Indexing"], 30,
  "Column selection, label-based .loc and position-based .iloc.",
  """
df["col"] returns a Series; df[["a", "b"]] returns a DataFrame.
.loc[row_labels, col_labels] is label-based and slice ends are INCLUSIVE.
.iloc[row_pos, col_pos] is position-based and slice ends are EXCLUSIVE.
""",
  """
df.loc[0, "score"]        # by label
df.iloc[:, 1]             # second column by position
df.loc[df["score"] > 80, ["name"]]
""")

C("Pd_Filtering", "Filtering rows", "Pandas", "Intermediate", "Apply", ["Pd_Selection", "Np_BooleanMask"], 25,
  "Boolean filtering, isin, query and between.",
  """
df[df["score"] > 80] keeps matching rows. Combine with & and | and parentheses.
df["city"].isin(["KTM", "PKR"]) tests membership. df.query("score > 80") is an alternative.
""",
  """
top = df[(df["score"] > 70) & (df["name"] != "Ben")]
""")

C("Pd_MissingData", "Handling missing data", "Pandas", "Intermediate", "Apply", ["Pd_Filtering"], 25,
  "Detecting and treating NaN with isna, dropna, fillna.",
  """
Missing values are NaN (or None/pd.NA). df.isna().sum() counts them per column.
df.dropna() removes rows with NaN; df.fillna(value) or df["c"].fillna(df["c"].mean()) imputes.
Most methods return a NEW object: assign the result back.
""",
  """
df["score"] = df["score"].fillna(df["score"].mean())
""")

C("Pd_GroupBy", "GroupBy and aggregation", "Pandas", "Advanced", "Analyze", ["Pd_Filtering", "Np_Aggregation"], 35,
  "Split-apply-combine with groupby, agg and named aggregations.",
  """
df.groupby("key")["value"].mean() computes one statistic per group.
.agg(["mean", "max"]) or named aggregations agg(avg=("score", "mean")) compute several.
Use .reset_index() to turn the group keys back into columns.
""",
  """
df.groupby("dept")["salary"].agg(["mean", "count"])
""")

C("Pd_Merge", "Merging and joining", "Pandas", "Advanced", "Apply", ["Pd_Selection"], 30,
  "pd.merge with inner, left, right and outer joins; pd.concat.",
  """
pd.merge(left, right, on="key", how="inner"|"left"|"right"|"outer") combines tables like SQL.
pd.concat([df1, df2]) stacks them vertically (axis=0) or side by side (axis=1).
""",
  """
pd.merge(students, grades, on="student_id", how="left")
""")

C("Pd_Apply", "Transforming columns (apply, map, vectorized)", "Pandas", "Intermediate", "Apply",
  ["Pd_Selection", "Py_Lambda"], 25,
  "Creating new columns with vectorized ops, .map and .apply.",
  """
Prefer vectorized expressions: df["total"] = df["a"] + df["b"].
For custom logic use df["c"].apply(func) or .map(dict). String methods live under .str.
""",
  """
df["passed"] = df["score"].apply(lambda s: s >= 50)
df["name_upper"] = df["name"].str.upper()
""")

C("Pd_Sorting", "Sorting and ranking", "Pandas", "Beginner", "Apply", ["Pd_DataFrame"], 15,
  "sort_values, sort_index, nlargest, rank.",
  """
df.sort_values("score", ascending=False) sorts rows. Sort by several columns with a list.
df.nlargest(3, "score") is a shortcut for the top-n rows.
""",
  """
df.sort_values(["dept", "score"], ascending=[True, False])
""")

C("Pd_Pivot", "Pivot tables and reshaping", "Pandas", "Advanced", "Analyze", ["Pd_GroupBy"], 30,
  "pivot_table, melt and crosstab.",
  """
pd.pivot_table(df, index="row_key", columns="col_key", values="v", aggfunc="mean") reshapes
long data to wide. df.melt() goes the other way. pd.crosstab counts combinations.
""",
  """
pd.pivot_table(sales, index="region", columns="year", values="revenue", aggfunc="sum")
""")

# ---------------- Matplotlib ----------------
C("Plt_Basics", "Line plots with pyplot", "Matplotlib", "Beginner", "Apply", ["Np_ArrayCreation"], 20,
  "The Figure/Axes model and basic line plots.",
  """
fig, ax = plt.subplots() creates a Figure and an Axes. ax.plot(x, y) draws a line.
The object-oriented (ax.*) interface is recommended over the implicit plt.* state machine.
""",
  """
import matplotlib.pyplot as plt
x = np.linspace(0, 10, 100)
fig, ax = plt.subplots()
ax.plot(x, np.sin(x))
""")

C("Plt_Labels", "Titles, labels and legends", "Matplotlib", "Beginner", "Apply", ["Plt_Basics"], 15,
  "Annotating plots: set_title, set_xlabel, set_ylabel, legend.",
  """
ax.set_title(), ax.set_xlabel(), ax.set_ylabel() label a chart.
Pass label="..." to each plot call and then call ax.legend().
""",
  """
ax.plot(x, np.sin(x), label="sin")
ax.plot(x, np.cos(x), label="cos")
ax.set_title("Trig functions"); ax.set_xlabel("x"); ax.legend()
""")

C("Plt_Scatter", "Scatter plots", "Matplotlib", "Beginner", "Apply", ["Plt_Labels"], 15,
  "Visualising the relationship between two variables.",
  """
ax.scatter(x, y, c=values, s=sizes, alpha=0.7) draws points. Colour by a third variable with c=
and add plt.colorbar(...) for a scale.
""",
  """
ax.scatter(df["hours"], df["score"], alpha=0.7)
""")

C("Plt_BarHist", "Bar charts and histograms", "Matplotlib", "Beginner", "Apply", ["Plt_Labels"], 20,
  "Comparing categories (bar) and showing distributions (hist).",
  """
ax.bar(categories, heights) compares categories. ax.hist(data, bins=20) shows a distribution
of a numeric variable. Choose bins thoughtfully.
""",
  """
ax.bar(["A", "B", "C"], [5, 3, 7])
ax.hist(rng.normal(size=500), bins=30)
""")

C("Plt_Subplots", "Multiple subplots", "Matplotlib", "Intermediate", "Apply", ["Plt_Labels", "Np_Indexing"], 25,
  "Grids of Axes with plt.subplots(nrows, ncols).",
  """
fig, axes = plt.subplots(2, 2, figsize=(8, 6)) returns a 2-D array of Axes; index it like
axes[0, 1]. fig.tight_layout() avoids overlapping labels.
""",
  """
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].hist(data); axes[1].boxplot(data)
fig.tight_layout()
""")

C("Plt_Customize", "Styling and saving figures", "Matplotlib", "Intermediate", "Apply", ["Plt_Labels"], 20,
  "Colours, line styles, markers, limits, styles and savefig.",
  """
ax.plot(x, y, color="tab:red", linestyle="--", marker="o"). ax.set_xlim/ylim set ranges.
plt.style.use("ggplot") changes the theme. fig.savefig("plot.png", dpi=150, bbox_inches="tight").
""",
  """
fig.savefig("figure.png", dpi=150, bbox_inches="tight")
""")

C("Plt_PandasPlot", "Plotting from pandas", "Matplotlib", "Intermediate", "Apply", ["Plt_Basics", "Pd_GroupBy"], 20,
  "df.plot(kind=...) and combining pandas with Axes.",
  """
DataFrames and Series have a .plot() method that uses Matplotlib: df.plot(kind="bar", ax=ax).
It returns an Axes, so you can keep customising with ax.set_title etc.
""",
  """
ax = df.groupby("dept")["salary"].mean().plot(kind="bar")
ax.set_ylabel("Mean salary")
""")

# ---------------- scikit-learn ----------------
C("Sk_Workflow", "The ML workflow and estimator API", "ScikitLearn", "Beginner", "Understand",
  ["Py_OOP", "Pd_DataFrame"], 25,
  "Features X, target y, and the fit / predict / score API.",
  """
Every scikit-learn estimator follows the same API: create it, call .fit(X, y) to learn,
then .predict(X_new). X is 2-D (n_samples, n_features); y is 1-D. .score() gives a default metric.
""",
  """
from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X, y)
preds = model.predict(X_new)
""")

C("Sk_TrainTestSplit", "Train/test split", "ScikitLearn", "Beginner", "Apply", ["Sk_Workflow"], 20,
  "Holding out data to estimate generalisation.",
  """
train_test_split(X, y, test_size=0.2, random_state=42) splits data. Fit only on the training set
and evaluate on the test set, otherwise the score is over-optimistic. Use stratify=y for classes.
""",
  """
from sklearn.model_selection import train_test_split
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=0)
""")

C("Sk_Preprocessing", "Feature scaling", "ScikitLearn", "Intermediate", "Apply", ["Sk_TrainTestSplit", "Np_Broadcasting"], 25,
  "StandardScaler and MinMaxScaler, and avoiding data leakage.",
  """
Many models need features on similar scales. StandardScaler gives mean 0 and std 1.
fit the scaler on TRAINING data only, then transform both train and test (fit_transform on train).
""",
  """
from sklearn.preprocessing import StandardScaler
sc = StandardScaler()
X_tr_s = sc.fit_transform(X_tr)
X_te_s = sc.transform(X_te)
""")

C("Sk_Encoding", "Encoding categorical features", "ScikitLearn", "Intermediate", "Apply", ["Sk_Preprocessing", "Pd_Apply"], 25,
  "OneHotEncoder, OrdinalEncoder and pd.get_dummies.",
  """
Models need numbers. One-hot encoding turns a category into binary columns (OneHotEncoder or
pd.get_dummies). Use handle_unknown="ignore" so unseen test categories do not crash.
""",
  """
from sklearn.preprocessing import OneHotEncoder
enc = OneHotEncoder(handle_unknown="ignore")
X_cat = enc.fit_transform(df[["city"]])
""")

C("Sk_LinearRegression", "Linear regression", "ScikitLearn", "Intermediate", "Apply", ["Sk_TrainTestSplit", "Np_LinearAlgebra"], 30,
  "Fitting and interpreting a linear model for a numeric target.",
  """
LinearRegression fits y ≈ w·x + b by least squares. Inspect coef_ and intercept_.
Evaluate with R² (model.score), mean_squared_error or mean_absolute_error.
""",
  """
lr = LinearRegression().fit(X_tr, y_tr)
print(lr.coef_, lr.intercept_, lr.score(X_te, y_te))
""")

C("Sk_Classification", "Classification (logistic regression, k-NN)", "ScikitLearn", "Intermediate", "Apply",
  ["Sk_TrainTestSplit", "Sk_Preprocessing"], 30,
  "Predicting categories with LogisticRegression and KNeighborsClassifier.",
  """
Classifiers predict a class label. LogisticRegression is a linear classifier that also gives
probabilities via predict_proba. KNeighborsClassifier votes among the k nearest training points
(scale your features first!).
""",
  """
from sklearn.linear_model import LogisticRegression
clf = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)
print(clf.score(X_te, y_te))
""")

C("Sk_Trees", "Decision trees and random forests", "ScikitLearn", "Intermediate", "Apply", ["Sk_Classification"], 30,
  "Tree-based models, max_depth and feature_importances_.",
  """
DecisionTreeClassifier splits features into rules; limit max_depth to avoid overfitting.
RandomForestClassifier averages many trees for better accuracy. feature_importances_ ranks features.
Trees do not need feature scaling.
""",
  """
from sklearn.ensemble import RandomForestClassifier
rf = RandomForestClassifier(n_estimators=100, random_state=0).fit(X_tr, y_tr)
""")

C("Sk_Clustering", "Clustering with k-means", "ScikitLearn", "Intermediate", "Apply", ["Sk_Preprocessing"], 25,
  "Unsupervised grouping with KMeans; choosing k.",
  """
KMeans(n_clusters=k) groups samples without labels: fit(X) then labels_ or predict(X).
inertia_ measures within-cluster spread; the elbow method helps choose k.
""",
  """
from sklearn.cluster import KMeans
km = KMeans(n_clusters=3, n_init=10, random_state=0).fit(X)
print(km.labels_[:10])
""")

C("Sk_Metrics", "Model evaluation metrics", "ScikitLearn", "Advanced", "Evaluate", ["Sk_Classification", "Sk_LinearRegression"], 30,
  "Accuracy, precision, recall, F1, confusion matrix, MSE and R².",
  """
Classification: accuracy_score, precision_score, recall_score, f1_score, confusion_matrix.
Accuracy can mislead on imbalanced data; look at precision/recall.
Regression: mean_squared_error, mean_absolute_error, r2_score.
""",
  """
from sklearn.metrics import confusion_matrix, f1_score
print(confusion_matrix(y_te, preds), f1_score(y_te, preds))
""")

C("Sk_CrossValidation", "Cross-validation", "ScikitLearn", "Advanced", "Evaluate", ["Sk_Metrics"], 25,
  "cross_val_score and k-fold validation.",
  """
cross_val_score(model, X, y, cv=5) trains and scores the model on 5 different splits, giving a
more reliable estimate than one train/test split. Report the mean and standard deviation.
""",
  """
from sklearn.model_selection import cross_val_score
scores = cross_val_score(clf, X, y, cv=5)
print(scores.mean(), scores.std())
""")

C("Sk_Pipeline", "Pipelines", "ScikitLearn", "Advanced", "Create", ["Sk_Preprocessing", "Sk_Encoding", "Sk_CrossValidation"], 30,
  "Chaining preprocessing and model with Pipeline and ColumnTransformer.",
  """
Pipeline([("scale", StandardScaler()), ("model", LogisticRegression())]) behaves like one estimator,
so preprocessing is re-fitted inside every CV fold: no leakage. ColumnTransformer applies different
steps to numeric and categorical columns.
""",
  """
from sklearn.pipeline import make_pipeline
pipe = make_pipeline(StandardScaler(), LogisticRegression())
pipe.fit(X_tr, y_tr)
""")

C("Sk_GridSearch", "Hyperparameter tuning", "ScikitLearn", "Advanced", "Evaluate", ["Sk_Pipeline"], 30,
  "GridSearchCV and RandomizedSearchCV.",
  """
GridSearchCV(estimator, param_grid, cv=5) tries every parameter combination with cross-validation.
For pipelines, name parameters step__param (e.g. "model__C"). Read best_params_ and best_score_.
""",
  """
from sklearn.model_selection import GridSearchCV
gs = GridSearchCV(pipe, {"logisticregression__C": [0.1, 1, 10]}, cv=5).fit(X, y)
print(gs.best_params_)
""")

# Symmetric "relatedTo" links (non-prerequisite associations)
RELATED = [
    ("Py_Lists", "Np_ArrayCreation"),
    ("Py_Dicts", "Pd_Series"),
    ("Np_BooleanMask", "Pd_Filtering"),
    ("Np_Aggregation", "Pd_GroupBy"),
    ("Py_Lambda", "Pd_Apply"),
    ("Py_OOP", "Sk_Workflow"),
    ("Pd_GroupBy", "Plt_PandasPlot"),
    ("Plt_Scatter", "Sk_LinearRegression"),
    ("Plt_Scatter", "Sk_Clustering"),
    ("Sk_Metrics", "Plt_Subplots"),
]

# --------------------------------------------------------------------------
# Misconceptions (bug library). error_pattern is a regex matched against the
# grader's error output; remediates = concept(s) to review.
# --------------------------------------------------------------------------
MISCONCEPTIONS = {
    "MC_OffByOne": dict(label="Off-by-one / index out of range",
        pattern=r"IndexError: (list|string|tuple) index out of range|IndexError: index \d+ is out of bounds",
        description="Indices start at 0 and the last valid index is len(x) - 1; range(n) stops at n - 1.",
        concepts=["Py_Lists", "Np_Indexing"]),
    "MC_KeyMissing": dict(label="Accessing a key or column that does not exist",
        pattern=r"KeyError",
        description="The key/column name is not present. Check spelling and case, print d.keys() or df.columns, or use .get().",
        concepts=["Py_Dicts", "Pd_Selection"]),
    "MC_TypeMixing": dict(label="Mixing incompatible types",
        pattern=r"TypeError: (can only concatenate|unsupported operand|must be str|'<' not supported)",
        description="Python does not convert types implicitly. Convert explicitly with str(), int() or float().",
        concepts=["Py_Variables", "Py_Strings"]),
    "MC_NoneReturn": dict(label="Function returns None (missing return)",
        pattern=r"(NoneType|got None|returned None|is None)",
        description="A function without a return statement returns None. Printing a value is not the same as returning it.",
        concepts=["Py_Functions"]),
    "MC_IndentScope": dict(label="Indentation / block structure error",
        pattern=r"IndentationError|TabError|expected an indented block",
        description="Python uses indentation to define blocks. Use 4 spaces consistently after a line ending with ':'.",
        concepts=["Py_Conditionals", "Py_Loops"]),
    "MC_Syntax": dict(label="Syntax error",
        pattern=r"SyntaxError",
        description="Check for missing colons, unmatched brackets/quotes, or = used instead of ==.",
        concepts=["Py_Variables"]),
    "MC_UndefinedName": dict(label="Using a name before defining or importing it",
        pattern=r"NameError: name '(\w+)' is not defined",
        description="The variable or module was not defined. Did you forget an import (e.g. import numpy as np) or misspell a name?",
        concepts=["Py_Modules", "Py_Variables"]),
    "MC_ShapeMismatch": dict(label="Array shape mismatch / broadcasting error",
        pattern=r"operands could not be broadcast|shapes .* not aligned|matmul: Input operand|cannot reshape array",
        description="Shapes must be compatible: compare dimensions from the right; each pair must be equal or one of them 1. Print .shape to debug.",
        concepts=["Np_Broadcasting", "Np_Reshape", "Np_LinearAlgebra"]),
    "MC_AndOrArrays": dict(label="Using and/or with arrays or Series",
        pattern=r"truth value of an? (array|Series|DataFrame).*is ambiguous",
        description="Use & and | (with parentheses around each condition) for element-wise logic, not 'and'/'or'.",
        concepts=["Np_BooleanMask", "Pd_Filtering"]),
    "MC_InplaceAssumption": dict(label="Assuming pandas methods modify in place",
        pattern=r"(still contains NaN|not modified in place|NaN values remain)",
        description="Most pandas methods (fillna, dropna, sort_values, rename) return a new object. Assign the result: df = df.dropna().",
        concepts=["Pd_MissingData"]),
    "MC_LocIloc": dict(label="Confusing .loc and .iloc",
        pattern=r"(Location based indexing can only have|Cannot index by location index with a non-integer key|iloc cannot enlarge|cannot do positional indexing)",
        description=".loc uses labels (inclusive slice end); .iloc uses integer positions (exclusive slice end).",
        concepts=["Pd_Selection"]),
    "MC_1DFeatures": dict(label="Passing a 1-D array as X",
        pattern=r"Expected 2D array, got 1D array|Reshape your data",
        description="scikit-learn expects X with shape (n_samples, n_features). Use X.reshape(-1, 1) or df[['col']] (double brackets).",
        concepts=["Sk_Workflow", "Np_Reshape"]),
    "MC_NotFitted": dict(label="Predicting before fitting",
        pattern=r"NotFittedError|is not fitted yet",
        description="Call .fit(X_train, y_train) on an estimator before .predict() or .transform().",
        concepts=["Sk_Workflow"]),
    "MC_DataLeakage": dict(label="Fitting preprocessing on the test set (data leakage)",
        pattern=r"(data leakage|scaler fitted on test|fit on the full dataset)",
        description="Fit scalers/encoders on training data only, then .transform() the test set, or use a Pipeline.",
        concepts=["Sk_Preprocessing", "Sk_Pipeline"]),
    "MC_NaNInModel": dict(label="Passing NaN values to a model",
        pattern=r"Input (X )?contains NaN|Input contains infinity",
        description="Most estimators cannot handle missing values. Impute (SimpleImputer/fillna) or drop them first.",
        concepts=["Pd_MissingData", "Sk_Preprocessing"]),
    "MC_StringFeatures": dict(label="Passing text categories to a numeric model",
        pattern=r"could not convert string to float|not compatible with arrays of bytes/strings",
        description="Encode categorical columns (OneHotEncoder / pd.get_dummies) before fitting.",
        concepts=["Sk_Encoding"]),
    "MC_AttributeMisuse": dict(label="Calling a method or attribute that does not exist",
        pattern=r"AttributeError: '(\w+)' object has no attribute",
        description="The object does not have that attribute. Check its type with type(x) and read the docs (e.g. lists have no .shape).",
        concepts=["Py_OOP", "Np_Attributes"]),
}

# --------------------------------------------------------------------------
# Exercises
#   kind: "coding" -> student code is executed, then `tests` (assert statements)
#         "mcq"    -> options list and index of correct answer
# --------------------------------------------------------------------------
EXERCISES = {}


def E(eid, concept, kind, diff, bloom, prompt, *, starter="", tests="", solution="",
      hints=(), options=(), answer=None, extra_concepts=(), misconceptions=()):
    EXERCISES[eid] = dict(concept=concept, kind=kind, difficulty=diff, bloom=bloom,
                          prompt=prompt.strip(), starter=starter.strip(), tests=tests.strip(),
                          solution=solution.strip(), hints=list(hints), options=list(options),
                          answer=answer, extra_concepts=list(extra_concepts),
                          misconceptions=list(misconceptions))


# ---- Core Python ----
E("Ex_Py_Variables_1", "Py_Variables", "mcq", "Beginner", "Remember",
  "What is the type of the value produced by `3 / 1` in Python 3?",
  options=["int", "float", "str", "bool"], answer=1,
  hints=["The / operator is 'true division'.", "True division always produces a float, even if the result is whole."])

E("Ex_Py_Variables_2", "Py_Variables", "coding", "Beginner", "Apply",
  "Create a variable `name` holding the string 'Python', a variable `version` holding the float 3.12, "
  "and a variable `is_fun` holding the boolean True.",
  starter="# your code here\n",
  tests="""
assert name == 'Python', "name should be 'Python'"
assert isinstance(version, float) and abs(version - 3.12) < 1e-9, "version should be the float 3.12"
assert is_fun is True, "is_fun should be True"
""",
  solution="name = 'Python'\nversion = 3.12\nis_fun = True",
  hints=["Strings go inside quotes.", "Booleans are written True / False with a capital letter."],
  misconceptions=["MC_Syntax"])

E("Ex_Py_Operators_1", "Py_Operators", "coding", "Beginner", "Apply",
  "Given `minutes = 135`, compute `hours` (whole hours) and `remaining` (leftover minutes) "
  "using floor division and modulo.",
  starter="minutes = 135\nhours = None\nremaining = None\n",
  tests="""
assert hours == 2, f"hours should be 2, got {hours}"
assert remaining == 15, f"remaining should be 15, got {remaining}"
""",
  solution="minutes = 135\nhours = minutes // 60\nremaining = minutes % 60",
  hints=["// is floor division.", "% gives the remainder."])

E("Ex_Py_Strings_1", "Py_Strings", "coding", "Beginner", "Apply",
  "Write a function `initials(full_name)` that returns the upper-case initials of a name, "
  "e.g. initials('ada lovelace') -> 'AL'. Ignore extra spaces.",
  starter="def initials(full_name):\n    pass\n",
  tests="""
assert initials('ada lovelace') == 'AL', initials('ada lovelace')
assert initials('  guido  van rossum ') == 'GVR'
assert initials('x') == 'X'
""",
  solution="def initials(full_name):\n    return ''.join(w[0].upper() for w in full_name.split())",
  hints=["str.split() with no arguments splits on any whitespace and drops empty pieces.",
         "Take word[0] of each word, then ''.join(...) them and call .upper()."],
  misconceptions=["MC_NoneReturn", "MC_OffByOne"])

E("Ex_Py_Lists_1", "Py_Lists", "coding", "Beginner", "Apply",
  "Given `nums = [4, 8, 15, 16, 23, 42]`, create `first_three` (the first three items), "
  "`last` (the last item) and `total` (sum of all items).",
  starter="nums = [4, 8, 15, 16, 23, 42]\n",
  tests="""
assert first_three == [4, 8, 15], first_three
assert last == 42, last
assert total == 108, total
""",
  solution="nums = [4, 8, 15, 16, 23, 42]\nfirst_three = nums[:3]\nlast = nums[-1]\ntotal = sum(nums)",
  hints=["Slicing nums[a:b] includes a and excludes b.", "Negative index -1 is the last element."],
  misconceptions=["MC_OffByOne"])

E("Ex_Py_TuplesSets_1", "Py_TuplesSets", "coding", "Beginner", "Apply",
  "Write `common_tags(a, b)` that returns a **sorted list** of the tags present in both lists a and b, without duplicates.",
  starter="def common_tags(a, b):\n    pass\n",
  tests="""
assert common_tags(['ml', 'python', 'ml'], ['python', 'ml', 'r']) == ['ml', 'python']
assert common_tags([], ['x']) == []
""",
  solution="def common_tags(a, b):\n    return sorted(set(a) & set(b))",
  hints=["Convert each list to a set.", "& is set intersection; sorted() returns a list."],
  misconceptions=["MC_NoneReturn"])

E("Ex_Py_Dicts_1", "Py_Dicts", "coding", "Beginner", "Apply",
  "Write `word_count(text)` that returns a dict mapping each lower-cased word to how many times it occurs.",
  starter="def word_count(text):\n    counts = {}\n    # your code\n    return counts\n",
  tests="""
r = word_count('the cat and The hat')
assert r == {'the': 2, 'cat': 1, 'and': 1, 'hat': 1}, r
assert word_count('') == {}
""",
  solution="def word_count(text):\n    counts = {}\n    for w in text.lower().split():\n        counts[w] = counts.get(w, 0) + 1\n    return counts",
  hints=["Loop over text.lower().split().", "counts.get(w, 0) returns 0 for unseen words."],
  misconceptions=["MC_KeyMissing"])

E("Ex_Py_Conditionals_1", "Py_Conditionals", "coding", "Beginner", "Apply",
  "Write `grade(score)` returning 'A' for score >= 80, 'B' for 65-79, 'C' for 50-64 and 'F' below 50.",
  starter="def grade(score):\n    pass\n",
  tests="""
assert [grade(s) for s in (95, 80, 79, 65, 64, 50, 49, 0)] == ['A','A','B','B','C','C','F','F']
""",
  solution="def grade(score):\n    if score >= 80:\n        return 'A'\n    elif score >= 65:\n        return 'B'\n    elif score >= 50:\n        return 'C'\n    return 'F'",
  hints=["Check the highest threshold first.", "Use elif so only one branch runs."],
  misconceptions=["MC_IndentScope", "MC_NoneReturn"])

E("Ex_Py_Loops_1", "Py_Loops", "coding", "Beginner", "Apply",
  "Write `count_evens(nums)` that returns how many even numbers are in the list, using a for loop.",
  starter="def count_evens(nums):\n    pass\n",
  tests="""
assert count_evens([1, 2, 3, 4, 6]) == 3
assert count_evens([]) == 0
assert count_evens([1, 3]) == 0
""",
  solution="def count_evens(nums):\n    c = 0\n    for n in nums:\n        if n % 2 == 0:\n            c += 1\n    return c",
  hints=["A number n is even when n % 2 == 0.", "Initialise a counter to 0 before the loop and return it after."],
  misconceptions=["MC_IndentScope", "MC_NoneReturn"])

E("Ex_Py_Loops_2", "Py_Loops", "mcq", "Beginner", "Understand",
  "How many times does the body of `for i in range(2, 10, 3):` execute?",
  options=["2", "3", "4", "8"], answer=1,
  hints=["List the values: start at 2, add 3, stop before 10.", "The values are 2, 5, 8."])

E("Ex_Py_Functions_1", "Py_Functions", "coding", "Beginner", "Apply",
  "Write `normalize(values)` that returns a new list where each value is divided by the maximum value. "
  "Example: normalize([2, 4, 8]) -> [0.25, 0.5, 1.0].",
  starter="def normalize(values):\n    pass\n",
  tests="""
assert normalize([2, 4, 8]) == [0.25, 0.5, 1.0]
assert normalize([5]) == [1.0]
""",
  solution="def normalize(values):\n    m = max(values)\n    return [v / m for v in values]",
  hints=["Compute max(values) once.", "Remember to return the list, not print it."],
  misconceptions=["MC_NoneReturn"])

E("Ex_Py_Comprehensions_1", "Py_Comprehensions", "coding", "Intermediate", "Apply",
  "Using ONE list comprehension, create `squares_of_odds` containing the squares of the odd numbers from 1 to 15 inclusive.",
  tests="""
assert squares_of_odds == [1, 9, 25, 49, 81, 121, 169, 225], squares_of_odds
""",
  solution="squares_of_odds = [x**2 for x in range(1, 16) if x % 2 == 1]",
  hints=["range(1, 16) includes 15.", "Add `if x % 2 == 1` at the end of the comprehension."],
  misconceptions=["MC_OffByOne"])

E("Ex_Py_Lambda_1", "Py_Lambda", "coding", "Intermediate", "Apply",
  "Given `students = [('Asha', 88), ('Ben', 74), ('Chen', 91)]`, create `ranked`: the list sorted by score, highest first, using sorted() with a lambda.",
  starter="students = [('Asha', 88), ('Ben', 74), ('Chen', 91)]\n",
  tests="""
assert ranked == [('Chen', 91), ('Asha', 88), ('Ben', 74)], ranked
""",
  solution="students = [('Asha', 88), ('Ben', 74), ('Chen', 91)]\nranked = sorted(students, key=lambda s: s[1], reverse=True)",
  hints=["key=lambda s: s[1] sorts by the second element.", "reverse=True gives descending order."])

E("Ex_Py_Exceptions_1", "Py_Exceptions", "coding", "Intermediate", "Apply",
  "Write `safe_divide(a, b)` that returns a / b, or None if b is zero. Use try/except, not an if.",
  starter="def safe_divide(a, b):\n    pass\n",
  tests="""
assert safe_divide(6, 3) == 2
assert safe_divide(1, 0) is None
assert 'except' in __student_source__, 'use try/except'
""",
  solution="def safe_divide(a, b):\n    try:\n        return a / b\n    except ZeroDivisionError:\n        return None",
  hints=["Dividing by zero raises ZeroDivisionError.", "Catch that specific exception and return None."])

E("Ex_Py_Modules_1", "Py_Modules", "mcq", "Beginner", "Remember",
  "Which statement lets you write `np.array(...)`?",
  options=["import numpy", "from numpy import *", "import numpy as np", "include numpy"], answer=2,
  hints=["np is an alias.", "`import X as Y` creates an alias Y."])

E("Ex_Py_FileIO_1", "Py_FileIO", "coding", "Intermediate", "Apply",
  "Write `save_and_count(path, lines)` that writes each string in `lines` to `path` on its own line, "
  "then reads the file back and returns the number of lines.",
  starter="def save_and_count(path, lines):\n    pass\n",
  tests="""
import tempfile, os
p = os.path.join(tempfile.mkdtemp(), 't.txt')
assert save_and_count(p, ['a', 'b', 'c']) == 3
assert open(p).read().splitlines() == ['a', 'b', 'c']
""",
  solution="def save_and_count(path, lines):\n    with open(path, 'w') as f:\n        for line in lines:\n            f.write(line + '\\n')\n    with open(path) as f:\n        return len(f.read().splitlines())",
  hints=["Use `with open(path, 'w') as f:`.", "Add '\\n' after each line when writing."])

E("Ex_Py_OOP_1", "Py_OOP", "coding", "Advanced", "Create",
  "Write a class `BankAccount` with `__init__(self, owner, balance=0)`, a `deposit(amount)` method, and a "
  "`withdraw(amount)` method that raises ValueError if the amount exceeds the balance.",
  tests="""
acc = BankAccount('Asha')
acc.deposit(100)
acc.withdraw(30)
assert acc.balance == 70 and acc.owner == 'Asha'
try:
    acc.withdraw(1000)
    raise AssertionError('withdraw should raise ValueError')
except ValueError:
    pass
""",
  solution="class BankAccount:\n    def __init__(self, owner, balance=0):\n        self.owner = owner\n        self.balance = balance\n    def deposit(self, amount):\n        self.balance += amount\n    def withdraw(self, amount):\n        if amount > self.balance:\n            raise ValueError('insufficient funds')\n        self.balance -= amount",
  hints=["Store attributes on self in __init__.", "Use `raise ValueError('...')` inside withdraw."],
  misconceptions=["MC_AttributeMisuse"])

# ---- NumPy ----
E("Ex_Np_ArrayCreation_1", "Np_ArrayCreation", "coding", "Beginner", "Apply",
  "Create `evens`: a NumPy array of the even numbers 0, 2, ..., 20 (inclusive) using np.arange, and "
  "`grid`: a 3x4 array of zeros.",
  starter="import numpy as np\n",
  tests="""
import numpy as np
assert isinstance(evens, np.ndarray)
assert evens.tolist() == list(range(0, 21, 2)), evens
assert grid.shape == (3, 4) and (grid == 0).all()
""",
  solution="import numpy as np\nevens = np.arange(0, 21, 2)\ngrid = np.zeros((3, 4))",
  hints=["np.arange's stop value is exclusive.", "np.zeros takes a shape tuple: (3, 4)."],
  misconceptions=["MC_OffByOne", "MC_UndefinedName"])

E("Ex_Np_Attributes_1", "Np_Attributes", "mcq", "Beginner", "Remember",
  "For `a = np.ones((4, 5, 2))`, what is `a.size`?",
  options=["3", "11", "40", "(4, 5, 2)"], answer=2,
  hints=["size is the total number of elements.", "Multiply the dimensions: 4*5*2."])

E("Ex_Np_Indexing_1", "Np_Indexing", "coding", "Beginner", "Apply",
  "Given `m = np.arange(1, 13).reshape(3, 4)`, extract `second_col` (the 2nd column), `last_row` "
  "(the last row) and `center` (rows 1-2, columns 1-2 as a 2x2 array).",
  starter="import numpy as np\nm = np.arange(1, 13).reshape(3, 4)\n",
  tests="""
assert second_col.tolist() == [2, 6, 10]
assert last_row.tolist() == [9, 10, 11, 12]
assert center.tolist() == [[6, 7], [10, 11]]
""",
  solution="import numpy as np\nm = np.arange(1, 13).reshape(3, 4)\nsecond_col = m[:, 1]\nlast_row = m[-1]\ncenter = m[1:3, 1:3]",
  hints=["m[:, j] selects column j for all rows.", "Remember indices start at 0, so the 2nd column is index 1."],
  misconceptions=["MC_OffByOne"])

E("Ex_Np_Vectorization_1", "Np_Vectorization", "coding", "Intermediate", "Apply",
  "Write `celsius_to_f(c)` that converts a NumPy array of Celsius temperatures to Fahrenheit "
  "(F = C * 9/5 + 32) WITHOUT a Python loop.",
  starter="import numpy as np\n\ndef celsius_to_f(c):\n    pass\n",
  tests="""
import numpy as np
r = celsius_to_f(np.array([0, 100, -40]))
assert np.allclose(r, [32, 212, -40]), r
assert 'for ' not in __student_source__ and 'while' not in __student_source__, 'do not use a loop'
""",
  solution="import numpy as np\n\ndef celsius_to_f(c):\n    return c * 9 / 5 + 32",
  hints=["Arithmetic on arrays is element-wise.", "Just write the formula with c and return it."],
  misconceptions=["MC_NoneReturn"])

E("Ex_Np_Aggregation_1", "Np_Aggregation", "coding", "Intermediate", "Apply",
  "`scores` has one row per student and one column per subject. Compute `subject_means` (mean of each "
  "column) and `best_student` (the row index of the student with the highest total).",
  starter="import numpy as np\nscores = np.array([[70, 80, 90], [88, 92, 79], [60, 75, 70]])\n",
  tests="""
import numpy as np
assert np.allclose(subject_means, [72.6667, 82.3333, 79.6667], atol=1e-3), subject_means
assert best_student == 1, best_student
""",
  solution="import numpy as np\nscores = np.array([[70, 80, 90], [88, 92, 79], [60, 75, 70]])\nsubject_means = scores.mean(axis=0)\nbest_student = scores.sum(axis=1).argmax()",
  hints=["axis=0 aggregates down the rows (one value per column).", "Use .sum(axis=1) then .argmax()."])

E("Ex_Np_Aggregation_2", "Np_Aggregation", "mcq", "Intermediate", "Understand",
  "For an array of shape (100, 3), what is the shape of `X.mean(axis=0)`?",
  options=["(100,)", "(3,)", "(1,)", "()"], answer=1,
  hints=["axis=0 is collapsed.", "One mean per column remains."])

E("Ex_Np_Broadcasting_1", "Np_Broadcasting", "coding", "Advanced", "Analyze",
  "Write `standardize(X)` that returns X with each COLUMN standardized to mean 0 and std 1 "
  "(use X.mean(axis=0) and X.std(axis=0)), using broadcasting and no loops.",
  starter="import numpy as np\n\ndef standardize(X):\n    pass\n",
  tests="""
import numpy as np
X = np.array([[1., 10.], [2., 20.], [3., 30.]])
Z = standardize(X)
assert Z.shape == X.shape
assert np.allclose(Z.mean(axis=0), 0) and np.allclose(Z.std(axis=0), 1), Z
""",
  solution="import numpy as np\n\ndef standardize(X):\n    return (X - X.mean(axis=0)) / X.std(axis=0)",
  hints=["X.mean(axis=0) has shape (n_features,), which broadcasts across rows.",
         "Return (X - mean) / std."],
  misconceptions=["MC_ShapeMismatch", "MC_NoneReturn"])

E("Ex_Np_Broadcasting_2", "Np_Broadcasting", "mcq", "Advanced", "Analyze",
  "Which operation raises a broadcasting error when A has shape (4, 3)?",
  options=["A + np.ones(3)", "A + np.ones((4, 1))", "A + np.ones(4)", "A + 5"], answer=2,
  hints=["Compare shapes from the right-most dimension.", "(4,3) vs (4,): the last dims are 3 and 4."],
  misconceptions=["MC_ShapeMismatch"])

E("Ex_Np_Reshape_1", "Np_Reshape", "coding", "Intermediate", "Apply",
  "Turn `flat = np.arange(12)` into `table` with 4 rows (let NumPy infer the columns), then create "
  "`stacked` by vertically stacking `table` on top of itself.",
  starter="import numpy as np\nflat = np.arange(12)\n",
  tests="""
assert table.shape == (4, 3), table.shape
assert stacked.shape == (8, 3), stacked.shape
""",
  solution="import numpy as np\nflat = np.arange(12)\ntable = flat.reshape(4, -1)\nstacked = np.vstack([table, table])",
  hints=["Use -1 for the dimension NumPy should infer.", "np.vstack takes a list of arrays."],
  misconceptions=["MC_ShapeMismatch"])

E("Ex_Np_BooleanMask_1", "Np_BooleanMask", "coding", "Intermediate", "Apply",
  "Given `temps`, create `mild` with only the temperatures between 15 and 25 inclusive, and "
  "`clipped` where negative temperatures are replaced by 0 (use np.where).",
  starter="import numpy as np\ntemps = np.array([-5, 12, 15, 22, 25, 31, -1])\n",
  tests="""
assert mild.tolist() == [15, 22, 25], mild
assert clipped.tolist() == [0, 12, 15, 22, 25, 31, 0], clipped
""",
  solution="import numpy as np\ntemps = np.array([-5, 12, 15, 22, 25, 31, -1])\nmild = temps[(temps >= 15) & (temps <= 25)]\nclipped = np.where(temps < 0, 0, temps)",
  hints=["Combine conditions with & and wrap each in parentheses.", "np.where(cond, value_if_true, original)."],
  misconceptions=["MC_AndOrArrays"])

E("Ex_Np_Random_1", "Np_Random", "coding", "Intermediate", "Apply",
  "Using `np.random.default_rng(0)`, create `dice`: 1000 integer rolls of a six-sided die (values 1-6).",
  starter="import numpy as np\n",
  tests="""
import numpy as np
assert dice.shape == (1000,)
assert dice.min() == 1 and dice.max() == 6, (dice.min(), dice.max())
""",
  solution="import numpy as np\nrng = np.random.default_rng(0)\ndice = rng.integers(1, 7, size=1000)",
  hints=["rng.integers(low, high, size) excludes high.", "Use rng.integers(1, 7, size=1000)."],
  misconceptions=["MC_OffByOne"])

E("Ex_Np_LinearAlgebra_1", "Np_LinearAlgebra", "coding", "Advanced", "Apply",
  "Solve the system 2x + y = 5 and x + 3y = 10. Store the solution array [x, y] in `sol` using np.linalg.solve.",
  starter="import numpy as np\n",
  tests="""
import numpy as np
assert np.allclose(sol, [1, 3]), sol
""",
  solution="import numpy as np\nA = np.array([[2, 1], [1, 3]])\nb = np.array([5, 10])\nsol = np.linalg.solve(A, b)",
  hints=["Write the coefficients as a 2x2 matrix A and the right-hand side as b.", "sol = np.linalg.solve(A, b)."],
  misconceptions=["MC_ShapeMismatch"])

# ---- pandas ----
E("Ex_Pd_Series_1", "Pd_Series", "coding", "Beginner", "Apply",
  "Create a Series `pop` from the dict {'KTM': 1.4, 'PKR': 0.5, 'LTP': 0.3} (millions) and store the "
  "name of the city with the largest population in `biggest`.",
  starter="import pandas as pd\n",
  tests="""
import pandas as pd
assert isinstance(pop, pd.Series) and pop['PKR'] == 0.5
assert biggest == 'KTM', biggest
""",
  solution="import pandas as pd\npop = pd.Series({'KTM': 1.4, 'PKR': 0.5, 'LTP': 0.3})\nbiggest = pop.idxmax()",
  hints=["pd.Series(dict) uses the keys as the index.", ".idxmax() returns the index label of the maximum."])

E("Ex_Pd_DataFrame_1", "Pd_DataFrame", "coding", "Beginner", "Apply",
  "Create a DataFrame `df` with columns 'name' (['Asha','Ben','Chen']) and 'score' ([88, 74, 91]). "
  "Then store the number of rows in `n_rows` and the mean score in `avg`.",
  starter="import pandas as pd\n",
  tests="""
import pandas as pd
assert list(df.columns) == ['name', 'score']
assert n_rows == 3
assert abs(avg - 84.3333) < 1e-3
""",
  solution="import pandas as pd\ndf = pd.DataFrame({'name': ['Asha','Ben','Chen'], 'score': [88, 74, 91]})\nn_rows = df.shape[0]\navg = df['score'].mean()",
  hints=["Pass a dict of lists to pd.DataFrame.", "df.shape[0] is the number of rows."],
  misconceptions=["MC_KeyMissing"])

E("Ex_Pd_ReadData_1", "Pd_ReadData", "coding", "Beginner", "Apply",
  "The variable `csv_text` holds CSV data. Read it into a DataFrame `df` using pd.read_csv and io.StringIO, "
  "using the 'id' column as the index.",
  starter="import pandas as pd\nimport io\ncsv_text = 'id,name,score\\n1,Asha,88\\n2,Ben,74\\n'\n",
  tests="""
assert df.index.name == 'id', df.index.name
assert df.loc[2, 'name'] == 'Ben'
""",
  solution="import pandas as pd\nimport io\ncsv_text = 'id,name,score\\n1,Asha,88\\n2,Ben,74\\n'\ndf = pd.read_csv(io.StringIO(csv_text), index_col='id')",
  hints=["io.StringIO(text) makes a string behave like a file.", "Use index_col='id'."])

E("Ex_Pd_Selection_1", "Pd_Selection", "coding", "Intermediate", "Apply",
  "From `df`, select `names` (the 'name' column as a Series), `first_two` (the first two rows by POSITION, all columns) "
  "and `ben_score` (Ben's score using .loc with the index label 'b').",
  starter="import pandas as pd\ndf = pd.DataFrame({'name': ['Asha', 'Ben', 'Chen'], 'score': [88, 74, 91]}, index=['a', 'b', 'c'])\n",
  tests="""
import pandas as pd
assert isinstance(names, pd.Series) and names.tolist() == ['Asha', 'Ben', 'Chen']
assert first_two.shape == (2, 2) and first_two.index.tolist() == ['a', 'b']
assert ben_score == 74
""",
  solution="import pandas as pd\ndf = pd.DataFrame({'name': ['Asha', 'Ben', 'Chen'], 'score': [88, 74, 91]}, index=['a', 'b', 'c'])\nnames = df['name']\nfirst_two = df.iloc[:2]\nben_score = df.loc['b', 'score']",
  hints=[".iloc is position-based, .loc is label-based.", "df.loc['b', 'score'] gives a single value."],
  misconceptions=["MC_LocIloc", "MC_KeyMissing"])

E("Ex_Pd_Selection_2", "Pd_Selection", "mcq", "Intermediate", "Understand",
  "For a DataFrame with default integer index 0..9, how many rows does `df.loc[2:5]` return?",
  options=["3", "4", "5", "Error"], answer=1,
  hints=[".loc slicing is label-based.", ".loc includes the end label, so rows 2, 3, 4, 5."],
  misconceptions=["MC_LocIloc"])

E("Ex_Pd_Filtering_1", "Pd_Filtering", "coding", "Intermediate", "Apply",
  "From `df`, create `high_cs`: students in the 'CS' dept with score above 80.",
  starter="import pandas as pd\ndf = pd.DataFrame({'name': list('ABCDE'), 'dept': ['CS','EE','CS','CS','EE'], 'score': [85, 90, 70, 95, 60]})\n",
  tests="""
assert high_cs['name'].tolist() == ['A', 'D'], high_cs
""",
  solution="import pandas as pd\ndf = pd.DataFrame({'name': list('ABCDE'), 'dept': ['CS','EE','CS','CS','EE'], 'score': [85, 90, 70, 95, 60]})\nhigh_cs = df[(df['dept'] == 'CS') & (df['score'] > 80)]",
  hints=["Build two boolean conditions.", "Combine with & and wrap each condition in parentheses."],
  misconceptions=["MC_AndOrArrays"])

E("Ex_Pd_MissingData_1", "Pd_MissingData", "coding", "Intermediate", "Apply",
  "In `df`, fill the missing 'age' values with the column median, and drop rows where 'city' is missing. "
  "Store the result back in `df`.",
  starter="import pandas as pd\nimport numpy as np\ndf = pd.DataFrame({'age': [20, np.nan, 30, 40], 'city': ['KTM', 'PKR', None, 'KTM']})\n",
  tests="""
assert df['age'].isna().sum() == 0, 'age still contains NaN (did you assign the result back?)'
assert df['city'].isna().sum() == 0, 'city still contains NaN values remain'
assert len(df) == 3 and df['age'].tolist() == [20.0, 30.0, 40.0], df
""",
  solution="import pandas as pd\nimport numpy as np\ndf = pd.DataFrame({'age': [20, np.nan, 30, 40], 'city': ['KTM', 'PKR', None, 'KTM']})\ndf['age'] = df['age'].fillna(df['age'].median())\ndf = df.dropna(subset=['city'])",
  hints=["fillna returns a new Series: assign it back to df['age'].", "dropna(subset=['city']) only checks that column."],
  misconceptions=["MC_InplaceAssumption"])

E("Ex_Pd_GroupBy_1", "Pd_GroupBy", "coding", "Advanced", "Analyze",
  "Compute `dept_stats`: a DataFrame indexed by 'dept' with columns 'mean_salary' and 'headcount' "
  "(use groupby with named aggregation).",
  starter="import pandas as pd\ndf = pd.DataFrame({'dept': ['CS','EE','CS','ME','EE','CS'], 'salary': [100, 80, 120, 70, 90, 110]})\n",
  tests="""
assert set(dept_stats.columns) == {'mean_salary', 'headcount'}, dept_stats.columns
assert dept_stats.loc['CS', 'mean_salary'] == 110 and dept_stats.loc['CS', 'headcount'] == 3
assert dept_stats.loc['EE', 'mean_salary'] == 85
""",
  solution="import pandas as pd\ndf = pd.DataFrame({'dept': ['CS','EE','CS','ME','EE','CS'], 'salary': [100, 80, 120, 70, 90, 110]})\ndept_stats = df.groupby('dept').agg(mean_salary=('salary', 'mean'), headcount=('salary', 'count'))",
  hints=["df.groupby('dept').agg(new_name=('column', 'func'), ...)", "Use 'mean' and 'count' (or 'size')."],
  misconceptions=["MC_KeyMissing"])

E("Ex_Pd_Merge_1", "Pd_Merge", "coding", "Advanced", "Apply",
  "Merge `students` and `marks` so that EVERY student appears (even without marks). Store it in `merged`.",
  starter="import pandas as pd\nstudents = pd.DataFrame({'sid': [1, 2, 3], 'name': ['Asha', 'Ben', 'Chen']})\nmarks = pd.DataFrame({'sid': [1, 3], 'mark': [88, 91]})\n",
  tests="""
assert len(merged) == 3, len(merged)
assert merged['mark'].isna().sum() == 1
""",
  solution="import pandas as pd\nstudents = pd.DataFrame({'sid': [1, 2, 3], 'name': ['Asha', 'Ben', 'Chen']})\nmarks = pd.DataFrame({'sid': [1, 3], 'mark': [88, 91]})\nmerged = pd.merge(students, marks, on='sid', how='left')",
  hints=["Which join keeps all rows of the left table?", "pd.merge(students, marks, on='sid', how='left')."])

E("Ex_Pd_Apply_1", "Pd_Apply", "coding", "Intermediate", "Apply",
  "Add a column 'result' to `df` that is 'pass' if score >= 50 else 'fail', and a column 'name_len' with the length of each name.",
  starter="import pandas as pd\ndf = pd.DataFrame({'name': ['Asha', 'Bo', 'Chen'], 'score': [45, 50, 91]})\n",
  tests="""
assert df['result'].tolist() == ['fail', 'pass', 'pass'], df['result'].tolist()
assert df['name_len'].tolist() == [4, 2, 4]
""",
  solution="import pandas as pd\ndf = pd.DataFrame({'name': ['Asha', 'Bo', 'Chen'], 'score': [45, 50, 91]})\ndf['result'] = df['score'].apply(lambda s: 'pass' if s >= 50 else 'fail')\ndf['name_len'] = df['name'].str.len()",
  hints=["df['score'].apply(lambda s: ...) works element by element.", "String methods are under .str, e.g. .str.len()."])

E("Ex_Pd_Sorting_1", "Pd_Sorting", "coding", "Beginner", "Apply",
  "Create `top2`: the two rows of `df` with the highest score, highest first.",
  starter="import pandas as pd\ndf = pd.DataFrame({'name': ['A', 'B', 'C', 'D'], 'score': [70, 95, 88, 60]})\n",
  tests="""
assert top2['name'].tolist() == ['B', 'C'], top2
""",
  solution="import pandas as pd\ndf = pd.DataFrame({'name': ['A', 'B', 'C', 'D'], 'score': [70, 95, 88, 60]})\ntop2 = df.sort_values('score', ascending=False).head(2)",
  hints=["sort_values('score', ascending=False)", "Then .head(2), or use df.nlargest(2, 'score')."],
  misconceptions=["MC_InplaceAssumption"])

E("Ex_Pd_Pivot_1", "Pd_Pivot", "coding", "Advanced", "Analyze",
  "Create `table`: a pivot table of total revenue with regions as rows and years as columns.",
  starter="import pandas as pd\nsales = pd.DataFrame({'region': ['N','N','S','S','N'], 'year': [2023, 2024, 2023, 2024, 2024], 'revenue': [10, 12, 7, 9, 3]})\n",
  tests="""
assert table.loc['N', 2024] == 15 and table.loc['S', 2023] == 7, table
assert table.shape == (2, 2)
""",
  solution="import pandas as pd\nsales = pd.DataFrame({'region': ['N','N','S','S','N'], 'year': [2023, 2024, 2023, 2024, 2024], 'revenue': [10, 12, 7, 9, 3]})\ntable = pd.pivot_table(sales, index='region', columns='year', values='revenue', aggfunc='sum')",
  hints=["pd.pivot_table(data, index=..., columns=..., values=..., aggfunc=...)", "aggfunc='sum' for totals."])

# ---- Matplotlib ----
E("Ex_Plt_Basics_1", "Plt_Basics", "coding", "Beginner", "Apply",
  "Using the object-oriented API, create `fig, ax` with plt.subplots() and plot y = x**2 for x = np.arange(10) as a line.",
  starter="import numpy as np\nimport matplotlib.pyplot as plt\n",
  tests="""
import numpy as np
lines = ax.get_lines()
assert len(lines) == 1, 'expected exactly one line'
assert np.allclose(lines[0].get_ydata(), np.arange(10) ** 2)
""",
  solution="import numpy as np\nimport matplotlib.pyplot as plt\nx = np.arange(10)\nfig, ax = plt.subplots()\nax.plot(x, x**2)",
  hints=["fig, ax = plt.subplots()", "ax.plot(x, y)"],
  misconceptions=["MC_UndefinedName"])

E("Ex_Plt_Labels_1", "Plt_Labels", "coding", "Beginner", "Apply",
  "Plot sin and cos of x on the same Axes `ax` with labels 'sin' and 'cos', set the title to 'Waves', "
  "the x-label to 'x' and show a legend.",
  starter="import numpy as np\nimport matplotlib.pyplot as plt\nx = np.linspace(0, 2 * np.pi, 50)\nfig, ax = plt.subplots()\n",
  tests="""
assert ax.get_title() == 'Waves', ax.get_title()
assert ax.get_xlabel() == 'x'
assert ax.get_legend() is not None, 'call ax.legend()'
assert sorted(t.get_text() for t in ax.get_legend().get_texts()) == ['cos', 'sin']
""",
  solution="import numpy as np\nimport matplotlib.pyplot as plt\nx = np.linspace(0, 2 * np.pi, 50)\nfig, ax = plt.subplots()\nax.plot(x, np.sin(x), label='sin')\nax.plot(x, np.cos(x), label='cos')\nax.set_title('Waves')\nax.set_xlabel('x')\nax.legend()",
  hints=["Pass label='sin' to ax.plot.", "ax.legend() must be called AFTER plotting."])

E("Ex_Plt_Scatter_1", "Plt_Scatter", "coding", "Beginner", "Apply",
  "Make a scatter plot on `ax` of `hours` (x) against `score` (y).",
  starter="import matplotlib.pyplot as plt\nhours = [1, 2, 3, 4, 5]\nscore = [52, 60, 71, 80, 88]\nfig, ax = plt.subplots()\n",
  tests="""
cols = ax.collections
assert len(cols) == 1, 'expected one scatter collection'
assert cols[0].get_offsets().shape == (5, 2)
""",
  solution="import matplotlib.pyplot as plt\nhours = [1, 2, 3, 4, 5]\nscore = [52, 60, 71, 80, 88]\nfig, ax = plt.subplots()\nax.scatter(hours, score)",
  hints=["ax.scatter(x, y)"])

E("Ex_Plt_BarHist_1", "Plt_BarHist", "coding", "Beginner", "Apply",
  "On `ax`, draw a histogram of `data` with exactly 20 bins.",
  starter="import numpy as np\nimport matplotlib.pyplot as plt\ndata = np.random.default_rng(1).normal(size=300)\nfig, ax = plt.subplots()\n",
  tests="""
assert len(ax.patches) == 20, f'expected 20 bars, got {len(ax.patches)}'
""",
  solution="import numpy as np\nimport matplotlib.pyplot as plt\ndata = np.random.default_rng(1).normal(size=300)\nfig, ax = plt.subplots()\nax.hist(data, bins=20)",
  hints=["ax.hist(data, bins=...)"])

E("Ex_Plt_BarHist_2", "Plt_BarHist", "mcq", "Beginner", "Understand",
  "You want to show how exam marks are distributed across 300 students. Which chart fits best?",
  options=["Pie chart", "Histogram", "Line plot", "Bar chart of each student"], answer=1,
  hints=["You want the shape of a distribution of one numeric variable."])

E("Ex_Plt_Subplots_1", "Plt_Subplots", "coding", "Intermediate", "Apply",
  "Create a figure with a 1x2 grid of Axes called `axes`. Plot a histogram of `data` on the left "
  "Axes and a boxplot of `data` on the right Axes.",
  starter="import numpy as np\nimport matplotlib.pyplot as plt\ndata = np.random.default_rng(2).normal(size=200)\n",
  tests="""
assert axes.shape == (2,), axes.shape
assert len(axes[0].patches) > 0, 'left axes should contain a histogram'
assert len(axes[1].lines) > 0, 'right axes should contain a boxplot'
""",
  solution="import numpy as np\nimport matplotlib.pyplot as plt\ndata = np.random.default_rng(2).normal(size=200)\nfig, axes = plt.subplots(1, 2)\naxes[0].hist(data)\naxes[1].boxplot(data)",
  hints=["fig, axes = plt.subplots(1, 2)", "axes[0] is the left Axes, axes[1] the right."],
  misconceptions=["MC_OffByOne", "MC_AttributeMisuse"])

E("Ex_Plt_Customize_1", "Plt_Customize", "coding", "Intermediate", "Apply",
  "Plot y against x as a red dashed line with circle markers on `ax`, set the y-axis limits to (0, 10), "
  "and save the figure to the path stored in `out_path`.",
  starter="import matplotlib.pyplot as plt\nimport tempfile, os\nout_path = os.path.join(tempfile.mkdtemp(), 'plot.png')\nx = [1, 2, 3]\ny = [2, 5, 3]\nfig, ax = plt.subplots()\n",
  tests="""
import os
line = ax.get_lines()[0]
assert line.get_linestyle() == '--', line.get_linestyle()
assert line.get_marker() == 'o'
assert ax.get_ylim() == (0.0, 10.0), ax.get_ylim()
assert os.path.exists(out_path), 'figure was not saved'
""",
  solution="import matplotlib.pyplot as plt\nimport tempfile, os\nout_path = os.path.join(tempfile.mkdtemp(), 'plot.png')\nx = [1, 2, 3]\ny = [2, 5, 3]\nfig, ax = plt.subplots()\nax.plot(x, y, color='red', linestyle='--', marker='o')\nax.set_ylim(0, 10)\nfig.savefig(out_path)",
  hints=["ax.plot(x, y, color='red', linestyle='--', marker='o')", "fig.savefig(out_path)"])

E("Ex_Plt_PandasPlot_1", "Plt_PandasPlot", "coding", "Intermediate", "Apply",
  "Plot the mean score per dept as a bar chart using pandas' .plot(kind='bar'). Store the returned Axes in `ax` "
  "and set its y-label to 'Mean score'.",
  starter="import pandas as pd\nimport matplotlib.pyplot as plt\ndf = pd.DataFrame({'dept': ['CS', 'EE', 'CS', 'ME'], 'score': [80, 70, 90, 60]})\n",
  tests="""
assert len(ax.patches) == 3, 'expected 3 bars (one per dept)'
assert ax.get_ylabel() == 'Mean score'
""",
  solution="import pandas as pd\nimport matplotlib.pyplot as plt\ndf = pd.DataFrame({'dept': ['CS', 'EE', 'CS', 'ME'], 'score': [80, 70, 90, 60]})\nax = df.groupby('dept')['score'].mean().plot(kind='bar')\nax.set_ylabel('Mean score')",
  hints=["First compute df.groupby('dept')['score'].mean().", "Series.plot(kind='bar') returns an Axes."])

# ---- scikit-learn ----
E("Ex_Sk_Workflow_1", "Sk_Workflow", "mcq", "Beginner", "Understand",
  "What shape must the feature matrix X have for scikit-learn estimators?",
  options=["(n_features,)", "(n_samples, n_features)", "(n_features, n_samples)", "Any shape"], answer=1,
  hints=["One row per sample."], misconceptions=["MC_1DFeatures"])

E("Ex_Sk_Workflow_2", "Sk_Workflow", "coding", "Beginner", "Apply",
  "Fit a LinearRegression `model` that predicts `y` from the single feature `x`, then store the "
  "prediction for x = 10 in `pred` (a float).",
  starter="import numpy as np\nfrom sklearn.linear_model import LinearRegression\nx = np.array([1, 2, 3, 4, 5])\ny = np.array([3, 5, 7, 9, 11])\n",
  tests="""
assert abs(float(pred) - 21) < 1e-6, pred
""",
  solution="import numpy as np\nfrom sklearn.linear_model import LinearRegression\nx = np.array([1, 2, 3, 4, 5])\ny = np.array([3, 5, 7, 9, 11])\nmodel = LinearRegression().fit(x.reshape(-1, 1), y)\npred = model.predict([[10]])[0]",
  hints=["X must be 2-D: x.reshape(-1, 1).", "predict also expects 2-D input: [[10]]."],
  misconceptions=["MC_1DFeatures", "MC_NotFitted"])

E("Ex_Sk_TrainTestSplit_1", "Sk_TrainTestSplit", "coding", "Beginner", "Apply",
  "Split X and y into 80% train and 20% test with random_state=42, stratified by y. "
  "Name the outputs X_train, X_test, y_train, y_test.",
  starter="from sklearn.datasets import load_iris\nfrom sklearn.model_selection import train_test_split\nX, y = load_iris(return_X_y=True)\n",
  tests="""
import numpy as np
assert X_train.shape == (120, 4) and X_test.shape == (30, 4)
assert np.bincount(y_test).tolist() == [10, 10, 10], 'use stratify=y'
""",
  solution="from sklearn.datasets import load_iris\nfrom sklearn.model_selection import train_test_split\nX, y = load_iris(return_X_y=True)\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)",
  hints=["The order of outputs is X_train, X_test, y_train, y_test.", "Pass test_size=0.2, random_state=42, stratify=y."])

E("Ex_Sk_Preprocessing_1", "Sk_Preprocessing", "coding", "Intermediate", "Apply",
  "Scale the features with StandardScaler WITHOUT data leakage: fit on X_train only, then create "
  "`X_train_s` and `X_test_s`. Keep the fitted scaler in `scaler`.",
  starter="import numpy as np\nfrom sklearn.preprocessing import StandardScaler\nrng = np.random.default_rng(0)\nX_train = rng.normal(5, 2, size=(80, 3))\nX_test = rng.normal(5, 2, size=(20, 3)) + 100\n",
  tests="""
import numpy as np
assert np.allclose(X_train_s.mean(axis=0), 0, atol=1e-9)
assert np.allclose(scaler.mean_, X_train.mean(axis=0)), 'data leakage: scaler fitted on test or full data'
assert X_test_s.mean() > 10, 'data leakage: test set should be transformed with the TRAIN statistics'
""",
  solution="import numpy as np\nfrom sklearn.preprocessing import StandardScaler\nrng = np.random.default_rng(0)\nX_train = rng.normal(5, 2, size=(80, 3))\nX_test = rng.normal(5, 2, size=(20, 3)) + 100\nscaler = StandardScaler()\nX_train_s = scaler.fit_transform(X_train)\nX_test_s = scaler.transform(X_test)",
  hints=["Use fit_transform on the training set.", "Use only transform (not fit) on the test set."],
  misconceptions=["MC_DataLeakage", "MC_NotFitted"])

E("Ex_Sk_Encoding_1", "Sk_Encoding", "coding", "Intermediate", "Apply",
  "One-hot encode the 'city' column of `df` using pd.get_dummies and store the resulting DataFrame "
  "(with the original numeric column kept) in `encoded`.",
  starter="import pandas as pd\ndf = pd.DataFrame({'city': ['KTM', 'PKR', 'KTM', 'BRT'], 'rooms': [2, 3, 1, 4]})\n",
  tests="""
assert 'city' not in encoded.columns
assert {'rooms', 'city_KTM', 'city_PKR', 'city_BRT'} <= set(encoded.columns), list(encoded.columns)
assert encoded.shape == (4, 4)
""",
  solution="import pandas as pd\ndf = pd.DataFrame({'city': ['KTM', 'PKR', 'KTM', 'BRT'], 'rooms': [2, 3, 1, 4]})\nencoded = pd.get_dummies(df, columns=['city'])",
  hints=["pd.get_dummies(df, columns=['city'])"],
  misconceptions=["MC_StringFeatures"])

E("Ex_Sk_LinearRegression_1", "Sk_LinearRegression", "coding", "Intermediate", "Apply",
  "Fit a LinearRegression `lr` on (X_train, y_train) and store the test R² in `r2`, and the learned slope "
  "for the first feature in `slope`.",
  starter="import numpy as np\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.model_selection import train_test_split\nrng = np.random.default_rng(0)\nX = rng.uniform(0, 10, size=(200, 1))\ny = 3 * X[:, 0] + 4 + rng.normal(0, 1, 200)\nX_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)\n",
  tests="""
assert r2 > 0.95, r2
assert abs(slope - 3) < 0.2, slope
""",
  solution="import numpy as np\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.model_selection import train_test_split\nrng = np.random.default_rng(0)\nX = rng.uniform(0, 10, size=(200, 1))\ny = 3 * X[:, 0] + 4 + rng.normal(0, 1, 200)\nX_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)\nlr = LinearRegression().fit(X_train, y_train)\nr2 = lr.score(X_test, y_test)\nslope = lr.coef_[0]",
  hints=["lr.score(X_test, y_test) returns R².", "lr.coef_ is an array of slopes."],
  misconceptions=["MC_NotFitted"])

E("Ex_Sk_Classification_1", "Sk_Classification", "coding", "Intermediate", "Apply",
  "Train a LogisticRegression (max_iter=1000) `clf` on the breast-cancer training data and store the test accuracy in `acc`.",
  starter="from sklearn.datasets import load_breast_cancer\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.linear_model import LogisticRegression\nX, y = load_breast_cancer(return_X_y=True)\nX_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)\n",
  tests="""
assert acc > 0.9, acc
""",
  solution="from sklearn.datasets import load_breast_cancer\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.linear_model import LogisticRegression\nX, y = load_breast_cancer(return_X_y=True)\nX_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)\nclf = LogisticRegression(max_iter=1000).fit(X_train, y_train)\nacc = clf.score(X_test, y_test)",
  hints=["clf = LogisticRegression(max_iter=1000).fit(X_train, y_train)", "clf.score(X_test, y_test) is accuracy."])

E("Ex_Sk_Trees_1", "Sk_Trees", "coding", "Intermediate", "Apply",
  "Fit a RandomForestClassifier (n_estimators=100, random_state=0) `rf` on the iris data and store the "
  "index of the most important feature in `top_feature`.",
  starter="import numpy as np\nfrom sklearn.datasets import load_iris\nfrom sklearn.ensemble import RandomForestClassifier\nX, y = load_iris(return_X_y=True)\n",
  tests="""
import numpy as np
assert top_feature in (2, 3), top_feature
assert int(top_feature) == int(np.argmax(rf.feature_importances_))
""",
  solution="import numpy as np\nfrom sklearn.datasets import load_iris\nfrom sklearn.ensemble import RandomForestClassifier\nX, y = load_iris(return_X_y=True)\nrf = RandomForestClassifier(n_estimators=100, random_state=0).fit(X, y)\ntop_feature = int(np.argmax(rf.feature_importances_))",
  hints=["rf.feature_importances_ holds one value per feature.", "np.argmax gives the index of the largest."])

E("Ex_Sk_Clustering_1", "Sk_Clustering", "coding", "Intermediate", "Apply",
  "Cluster X into 3 groups with KMeans(n_clusters=3, n_init=10, random_state=0). Store the model in `km` "
  "and the cluster label of each sample in `labels`.",
  starter="from sklearn.datasets import make_blobs\nfrom sklearn.cluster import KMeans\nX, _ = make_blobs(n_samples=150, centers=3, random_state=0)\n",
  tests="""
import numpy as np
assert len(labels) == 150 and len(np.unique(labels)) == 3
assert km.cluster_centers_.shape == (3, 2)
""",
  solution="from sklearn.datasets import make_blobs\nfrom sklearn.cluster import KMeans\nX, _ = make_blobs(n_samples=150, centers=3, random_state=0)\nkm = KMeans(n_clusters=3, n_init=10, random_state=0).fit(X)\nlabels = km.labels_",
  hints=["KMeans(...).fit(X)", "Use km.labels_ (or km.fit_predict(X))."],
  misconceptions=["MC_NotFitted"])

E("Ex_Sk_Metrics_1", "Sk_Metrics", "coding", "Advanced", "Evaluate",
  "Given true labels and predictions, compute `cm` (confusion matrix), `prec` (precision) and `rec` (recall).",
  starter="from sklearn.metrics import confusion_matrix, precision_score, recall_score\ny_true = [1, 0, 1, 1, 0, 0, 1, 0]\ny_pred = [1, 0, 0, 1, 0, 1, 1, 0]\n",
  tests="""
assert cm.tolist() == [[3, 1], [1, 3]], cm
assert abs(prec - 0.75) < 1e-9 and abs(rec - 0.75) < 1e-9
""",
  solution="from sklearn.metrics import confusion_matrix, precision_score, recall_score\ny_true = [1, 0, 1, 1, 0, 0, 1, 0]\ny_pred = [1, 0, 0, 1, 0, 1, 1, 0]\ncm = confusion_matrix(y_true, y_pred)\nprec = precision_score(y_true, y_pred)\nrec = recall_score(y_true, y_pred)",
  hints=["Metric functions take (y_true, y_pred) in that order."])

E("Ex_Sk_Metrics_2", "Sk_Metrics", "mcq", "Advanced", "Evaluate",
  "A fraud dataset has 1% fraud cases. A model that always predicts 'not fraud' gets 99% accuracy. Which metric "
  "best exposes how useless it is?",
  options=["Accuracy", "Recall for the fraud class", "R²", "Mean squared error"], answer=1,
  hints=["How many fraud cases does it actually find?"])

E("Ex_Sk_CrossValidation_1", "Sk_CrossValidation", "coding", "Advanced", "Evaluate",
  "Use 5-fold cross_val_score to evaluate a DecisionTreeClassifier(max_depth=3, random_state=0) on iris. "
  "Store the array of scores in `scores` and their mean in `mean_score`.",
  starter="from sklearn.datasets import load_iris\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.model_selection import cross_val_score\nX, y = load_iris(return_X_y=True)\n",
  tests="""
assert len(scores) == 5
assert abs(mean_score - scores.mean()) < 1e-12 and mean_score > 0.9
""",
  solution="from sklearn.datasets import load_iris\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.model_selection import cross_val_score\nX, y = load_iris(return_X_y=True)\nscores = cross_val_score(DecisionTreeClassifier(max_depth=3, random_state=0), X, y, cv=5)\nmean_score = scores.mean()",
  hints=["cross_val_score(model, X, y, cv=5)"])

E("Ex_Sk_Pipeline_1", "Sk_Pipeline", "coding", "Advanced", "Create",
  "Build `pipe`: a Pipeline that standard-scales features then applies KNeighborsClassifier(n_neighbors=5). "
  "Fit it on the training data and store the test accuracy in `acc`.",
  starter="from sklearn.datasets import load_wine\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.neighbors import KNeighborsClassifier\nX, y = load_wine(return_X_y=True)\nX_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0, stratify=y)\n",
  tests="""
from sklearn.pipeline import Pipeline
assert isinstance(pipe, Pipeline)
assert len(pipe.steps) == 2
assert acc > 0.9, acc
""",
  solution="from sklearn.datasets import load_wine\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.neighbors import KNeighborsClassifier\nX, y = load_wine(return_X_y=True)\nX_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0, stratify=y)\npipe = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5)).fit(X_train, y_train)\nacc = pipe.score(X_test, y_test)",
  hints=["make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5))", "A pipeline has .fit and .score like any estimator."],
  misconceptions=["MC_DataLeakage"])

E("Ex_Sk_GridSearch_1", "Sk_GridSearch", "coding", "Advanced", "Evaluate",
  "Tune `n_neighbors` in [1, 3, 5, 7, 9] for the given pipeline using GridSearchCV with cv=5. "
  "Store the fitted search in `gs` and the best value of n_neighbors in `best_k`.",
  starter="from sklearn.datasets import load_iris\nfrom sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.neighbors import KNeighborsClassifier\nfrom sklearn.model_selection import GridSearchCV\nX, y = load_iris(return_X_y=True)\npipe = make_pipeline(StandardScaler(), KNeighborsClassifier())\n",
  tests="""
assert hasattr(gs, 'best_params_'), 'fit the GridSearchCV'
assert best_k in [1, 3, 5, 7, 9]
assert best_k == gs.best_params_['kneighborsclassifier__n_neighbors']
""",
  solution="from sklearn.datasets import load_iris\nfrom sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.neighbors import KNeighborsClassifier\nfrom sklearn.model_selection import GridSearchCV\nX, y = load_iris(return_X_y=True)\npipe = make_pipeline(StandardScaler(), KNeighborsClassifier())\ngs = GridSearchCV(pipe, {'kneighborsclassifier__n_neighbors': [1, 3, 5, 7, 9]}, cv=5).fit(X, y)\nbest_k = gs.best_params_['kneighborsclassifier__n_neighbors']",
  hints=["Pipeline parameter names are <stepname>__<param>.", "make_pipeline names steps by lower-cased class name: 'kneighborsclassifier'."],
  misconceptions=["MC_NotFitted"])
