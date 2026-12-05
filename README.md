# AI with Python

A small, beginner-friendly Python learning workspace. It currently contains
standalone scripts and Jupyter notebooks that introduce Python syntax and core
data types.

## What is here?

```text
AI with Python/
├── README.md                    # This orientation and usage guide
├── .gitignore                   # Local files excluded from Git
├── FirstCode/
│   ├── app.py                   # First standalone greeting
│   └── code.ipynb               # Main Python fundamentals notebook
└── ExampleCode/
    ├── app.py                   # Two basic print examples
    └── Pythonintro.ipynb        # Minimal notebook introduction
```

## Learning path

```mermaid
flowchart TD
    A[Start here: FirstCode/app.py] --> B[Run ExampleCode/app.py]
    B --> C[Open ExampleCode/Pythonintro.ipynb]
    C --> D[Work through FirstCode/code.ipynb]
    D --> E[Experiment and add new exercises]
```

The scripts are intentionally small. The notebooks contain the teaching
examples and are the main place to experiment.

## Quick start

The only requirement is Python. From the project root, run either script:

```powershell
python FirstCode\app.py
python ExampleCode\app.py
```

Expected output from `FirstCode\app.py`:

```text
Hello, Muzammil Ali!
```

To use the notebooks, open them in Jupyter Notebook, JupyterLab, or an editor
with notebook support. For example:

```powershell
jupyter notebook
```

Then open `ExampleCode/Pythonintro.ipynb` or `FirstCode/code.ipynb`.

## Concepts demonstrated

The exercises in `FirstCode/code.ipynb` follow this progression:

```text
output
└── print and formatted strings
    └── repetition
        └── for loops and range()
            └── values and types
                ├── strings, integers, booleans
                ├── lists       (ordered and changeable)
                ├── tuples      (ordered and immutable)
                ├── dictionaries (key/value pairs)
                └── sets        (unique values)
                    └── input and type conversion
                        └── functions and return values
```

| Location | Main idea | What to look for |
| --- | --- | --- |
| `FirstCode/app.py` | First executable script | A module docstring, a comment, and `print()` |
| `ExampleCode/app.py` | Sequential execution | Statements run from top to bottom |
| `ExampleCode/Pythonintro.ipynb` | Notebook basics | Running a code cell and viewing output |
| `FirstCode/code.ipynb` | Python fundamentals | Loops, collections, input, conversion, and functions |

## How the pieces relate

```mermaid
graph LR
    User[ learner ] -->|runs| Scripts[.py scripts]
    User -->|opens and runs cells| Notebooks[.ipynb notebooks]
    Scripts --> Terminal[terminal output]
    Notebooks --> NotebookOutput[cell output]
    Scripts -. share the same Python interpreter .-> Python[Python runtime]
    Notebooks -. share the same Python interpreter .-> Python
```

There is no web server, database, API, or package module yet. Every file can be
studied and run independently, which keeps the workspace easy to understand
while learning the language.

## Notes for contributors

- Keep beginner examples small and runnable on their own.
- Add a short comment when a line demonstrates a concept that may not be
  obvious to a newcomer.
- Put longer explanations in this README or notebook Markdown cells instead of
  making the Python code difficult to read.
- Do not commit `.venv` or `.venv-1`; they are local environments.
- If external packages are introduced, document them in a dependency file and
  update the setup instructions here.

## Troubleshooting

If `python` is not recognized, install Python and ensure it is available on
your PATH. If `jupyter` is not recognized, install Jupyter in the active Python
environment, then run the notebook command again.

## Current scope

This repository is an educational starting point, not a production application.
The clearest next step is to add small exercises with expected output, followed
by tests once the examples become reusable functions.
