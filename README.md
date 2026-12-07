# Python Calculator

A command-line calculator written in Python that evaluates math expressions safely. Built as a hands-on project after completing the Certified Associate in Machine Learning (CAML) course, to practise clean Python, error handling and unit testing.

## Features

- Operators: `+  -  *  /  //  %  **` and parentheses, with correct precedence
- Functions: `sqrt`, `abs`, `round`, `floor`, `ceil`, `log`, `log10`, `min`, `max`
- Constants: `pi`, `e`
- `ans` keyword to reuse your previous result
- Interactive mode with `history` and `clear` commands, or one-off calculations from the command line
- Friendly error messages for bad input (divide by zero, invalid syntax, unknown names)

## How it works

The calculator does **not** use `eval()`, which can run arbitrary code. It parses each expression into a syntax tree with Python's built-in `ast` module, then walks the tree and only allows a whitelist of operators, functions and constants. Anything else (strings, imports, attribute access, unknown functions) is rejected with an error. It also blocks huge calculations like `9 ** 9 ** 9` and complex-number results.

## Requirements

Python 3.8 or newer. No extra packages needed.

## Usage

Interactive mode:

```
$ python calculator.py
Python Calculator. Type 'help' for options or 'quit' to exit.
calc> 2 * (3 + 4)
14
calc> ans / 4
3.5
calc> sqrt(144) + pi
15.14159265
calc> history
2 * (3 + 4) = 14
ans / 4 = 3.5
sqrt(144) + pi = 15.14159265
calc> quit
```

One-off calculation:

```
$ python calculator.py "round(10 / 3, 2)"
3.33
```

On macOS or Linux, use `python3` instead of `python` if needed.

## Running the tests

```
python -m unittest -v
```

The test suite covers basic operations, precedence, functions, constants, number formatting and error cases, including attempts to run unsafe code.

## Project structure

```
python-calculator/
├── calculator.py        # calculator logic and command-line interface
├── test_calculator.py   # unit tests
├── README.md
└── .gitignore
```

## What I practised

- Parsing and safely evaluating input with the `ast` module
- Writing small, single-purpose functions with clear error handling
- Unit testing with `unittest`, including edge cases
- Documenting a project so others can run it

## Ideas for next steps

- Add a history file so calculations persist between sessions
- Add trigonometry functions and a degrees/radians option
- Build a simple GUI or web version
