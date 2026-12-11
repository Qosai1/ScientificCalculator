# Scientific Calculator with Function Plotting

A desktop scientific calculator built with Python 3 and Tkinter. It supports basic arithmetic, scientific functions, and plotting of mathematical functions on a Cartesian graph.

Expressions are evaluated with a custom parser built on Python's `ast` module. The application never calls `eval()`.

## Features

**Calculator**

- Addition, subtraction, multiplication, division, modulus (`%`), and decimal numbers
- Parentheses, with unclosed brackets closed automatically when you press `=`
- `C` clears the display and `DEL` removes the last character
- Square (`x²`), cube (`x³`), power (`^`), square root (`sqrt`), and reciprocal (`1/x`)
- `sin`, `cos`, `tan` with a **DEG / RAD** toggle (the default is DEG)
- `log` (base 10), `ln` (natural log), and factorial (`!`)
- Constants `pi` and `e`
- Input validation while typing (no double dots, no `5++3`, no unbalanced brackets)
- Error dialogs with a clear reason, for example division by zero or `sqrt(-1)`

**Function plotting**

- Enter a function of `x` and press **Draw**
- Several functions on the same graph, each with its own legend entry
- Click a legend entry to hide or show that function
- X and Y axes through the origin, grid lines, and numeric scales
- **Zoom In** and **Zoom Out** buttons, drag with the left mouse button to pan, and **Reset View**
- **Reset** clears all functions
- Points where a function is undefined (for example `log(x)` for `x <= 0`) are left out of the curve

## Requirements

- Python 3.10 or newer
- Tkinter (included with Python on Windows and macOS)
- NumPy and Matplotlib (listed in `requirements.txt`)

## Installation

### 1. Get the code

```bash
git clone https://github.com/Qosai1/ScientificCalculator.git
cd ScientificCalculator
```

### 2. Create a virtual environment (recommended)

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Tkinter if needed

- **Windows and macOS:** already included with the standard Python installer.
- **Linux (Debian/Ubuntu):** `sudo apt install python3-tk`
- **Linux (Fedora):** `sudo dnf install python3-tkinter`

### 4. Install the libraries

```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python main.py
```

On Linux and macOS you may need `python3 main.py`.

## How to Use

### Calculator

Use the buttons or type digits and symbols on the keyboard. Function names (`sin`, `sqrt`, `log`, and so on) are entered with their buttons. Press `=` to calculate.

| Input | Meaning |
|---|---|
| `2+3*4` | 14 (normal operator precedence) |
| `^` button | Power. It is entered as `**`, so `2**3` is 8 |
| `x²`, `x³` | Square and cube of the number before the button |
| `5!` or `(2+3)!` | Factorial |
| `sin(30)` | 0.5 in DEG mode |
| `10%3` | 1 (modulus) |

Press `DEG` or `RAD` to switch the angle mode used by `sin`, `cos`, and `tan`.

### Plotting

1. Press **Plot** in the calculator window to open the graph window.
2. Type a function of `x` and press **Draw**. Examples: `sin(x)`, `x**2 - 4`, `sqrt(x)`, `log(x)`, `1/x`.
3. Draw more functions to compare them on the same graph.
4. Use **Zoom In**, **Zoom Out**, mouse dragging, and **Reset View** to navigate.
5. Use **Reset** to clear the graph.

Rules for plot expressions:

- Write powers as `**` (for example `x**2`), not `^`.
- Write multiplication explicitly: `2*x`, not `2x`.
- Plots always use radians, so `sin(x)` draws the standard wave.
- Supported names: `sin`, `cos`, `tan`, `sqrt`, `log`, `ln`, `factorial`, `reciprocal`, `cube`, and the constants `pi` and `e`.

## Project Structure

```
ScientificCalculator/
├── main.py              # Entry point
├── interface.py         # CalculatorUI: window, buttons, input validation
├── parser.py            # CalculatorParser: safe expression evaluator (no Tkinter)
├── plotter.py           # FunctionPlotter: graph window and Matplotlib canvas
├── plot_navigation.py   # PlotNavigation: zoom, pan, reset view
├── test_plotter.py      # Parser tests (including expressions with x)
├── test_validation.py   # Input validation tests
├── requirements.txt
└── README.md
```

## How Expressions Are Evaluated Safely

`parser.py` converts the text into a syntax tree with `ast.parse` and then evaluates only the node types it allows: numbers, `x`, `pi`, `e`, the operators `+ - * / % **`, unary plus and minus, and calls to a fixed list of one-argument functions. Anything else, such as attribute access, imports, or unknown names, raises a `ValueError`. Expressions longer than 200 characters are rejected.

## Running the Tests

```bash
python -m unittest -v
```

`test_validation.py` imports the interface module, so Tkinter must be installed to run it.


## Technologies

Python 3, Tkinter, Matplotlib, NumPy, and the standard `math`, `ast`, and `unittest` modules.

## Author

Qosai Badaha