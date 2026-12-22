# AI with Python

A small, beginner-friendly Python learning workspace. It contains standalone
scripts, Jupyter notebooks, and small data files covering Python fundamentals,
object-oriented programming, exceptions, files, NumPy, and Pandas.

## Learning path

1. Run `FirstCode/app.py` to verify Python is installed.
2. Run the examples in `ExampleCode/` and `FirstCode/`.
3. Work through the notebooks for language fundamentals and OOP.
4. Explore `exceptionHandling/` and `fileSystem/` before NumPy/Pandas.

## Project layout

```text
AI with Python/
|-- README.md
|-- FirstCode/       # First script and Python fundamentals notebook
|-- ExampleCode/     # Basic scripts, notebook, and optional dependencies
|-- OOPInPython/     # Classes and object-oriented practice
|-- exceptionHandling/ # Exception-handling practice
|-- fileSystem/       # Text, CSV, JSON, and configuration-file practice
|-- NumPy/            # List-versus-array operation comparison
`-- Pandas/           # DataFrame filtering and export examples
```

The scripts are intentionally small. The notebooks contain the teaching
examples and are the main place to experiment.

## How Python code runs

This is the mental model to use while reading every example:

```mermaid
flowchart LR
    A[Write Python statements] --> B[Python interpreter]
    B --> C{Next statement?}
    C -->|yes| B
    C -->|no| D[Program finishes]
```

Python normally executes statements from top to bottom. A loop, function, or
conditional changes that straight-line flow deliberately; the notebooks show
each of those changes with small examples.

## Quick start

The only requirement for the scripts is Python. From the project root, run:

```powershell
python FirstCode\app.py
python ExampleCode\app.py
python OOPInPython\app.py
python exceptionHandling\app.py
python fileSystem\app.py
```

`NumPy/app.py` requires NumPy. `Pandas/app.py` requires Pandas and an Excel
writer such as OpenPyXL. Run those scripts from the project root:

```powershell
python NumPy\app.py
python Pandas\app.py
```

To use the notebooks, open them in Jupyter Notebook, JupyterLab, or an editor
with notebook support:

```powershell
jupyter notebook
```

Then open `ExampleCode/Pythonintro.ipynb`, `FirstCode/code.ipynb`, or
`OOPInPython/code.ipynb`.

## Concepts demonstrated

| Location | Main idea |
| --- | --- |
| `FirstCode/app.py` | First executable script |
| `ExampleCode/app.py` | Sequential execution |
| `ExampleCode/Pythonintro.ipynb` | Notebook basics |
| `FirstCode/code.ipynb` | Loops, collections, input, conversion, and functions |
| `OOPInPython/code.ipynb` | Classes, attributes, and constructors |

## Core ideas at a glance

Use the data structure that matches the question you are asking:

```mermaid
flowchart TD
    Q[What kind of data do I have?] --> S[Unique values only?]
    S -->|yes| SET[set: {1, 2, 3}]
    S -->|no| K[Need names or keys?]
    K -->|yes| DICT[dict: {"name": "Ali"}]
    K -->|no| O[Need an ordered sequence?]
    O -->|changeable| LIST[list: ["a", "b"]]
    O -->|fixed| TUPLE[tuple: ("a", "b")]
```

For example, a list is useful for a changing collection, while a dictionary is
better when each value has a meaningful label:

```python
scores = [85, 92, 78]                 # ordered, changeable values
student = {"name": "Muzammil", "score": 92}  # labeled values

average = sum(scores) / len(scores)
print(f"{student['name']} has an average of {average:.1f}.")
```

Expected output:

```text
Muzammil has an average of 85.0.
```

## From functions to objects

Functions group behavior. Classes group related data and behavior so that you
can create multiple independent objects from one design:

```mermaid
flowchart LR
    S[Student class\nname, marks, average()] -->|creates| A[student_a\nAlice's data]
    S -->|creates| B[student_b\nBilal's data]
```

The `OOPInPython` notebook builds this idea step by step: define a class,
construct an object, read its attributes, then add a method that operates on
the object's own data.

## Notes for contributors

- Keep beginner examples small and runnable on their own.
- Keep comments accurate and concise; explain why a line exists when the code
  alone is not clear.
- Use comments to explain a learning point or decision, not to narrate every
  obvious statement.
- Keep commented-out experiments short and label how a learner can run them.
- Put longer explanations in this README or notebook Markdown cells.
- Do not commit `.venv` or `.venv-1`; they are local environments.
- If external packages are introduced, document them in a dependency file and
  update the setup instructions here.

## Current scope

This repository is an educational starting point, not a production
application. The next step is to complete the OOP exercises, then add small
reusable functions and tests.
