# AI with Python

A small, beginner-friendly Python learning workspace. It contains standalone
scripts and Jupyter notebooks that introduce Python syntax, core data types,
and the first object-oriented programming concepts.

## Learning path

1. Run `FirstCode/app.py` to verify Python is installed.
2. Run `ExampleCode/app.py` and open `ExampleCode/Pythonintro.ipynb`.
3. Work through `FirstCode/code.ipynb` for core language fundamentals.
4. Explore `OOPInPython/code.ipynb` for classes and constructors.

## Project layout

```text
AI with Python/
|-- README.md
|-- FirstCode/       # First script and Python fundamentals notebook
|-- ExampleCode/     # Basic scripts, notebook, and optional dependencies
`-- OOPInPython/     # Classes and object-oriented practice
```

The scripts are intentionally small. The notebooks contain the teaching
examples and are the main place to experiment.

## Quick start

The only requirement for the scripts is Python. From the project root, run:

```powershell
python FirstCode\app.py
python ExampleCode\app.py
python OOPInPython\app.py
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

## Notes for contributors

- Keep beginner examples small and runnable on their own.
- Keep comments accurate and concise; explain why a line exists when the code
  alone is not clear.
- Put longer explanations in this README or notebook Markdown cells.
- Do not commit `.venv` or `.venv-1`; they are local environments.
- If external packages are introduced, document them in a dependency file and
  update the setup instructions here.

## Current scope

This repository is an educational starting point, not a production
application. The next step is to complete the OOP exercises, then add small
reusable functions and tests.
