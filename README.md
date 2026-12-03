# Python Fundamentals Practice

A collection of small, focused Python scripts written to build fluency with core language concepts -- control flow, loops, functions, string manipulation, input validation, and basic math algorithms.

## Scripts Overview

### Loops, Math & Logic
| Script | Description | Key Concepts |
| :--- | :--- | :--- |
| `no_mult.py` | Multiplies two integers ($x \times y$) without using the `*` operator, supporting negative values. | `for` loops, `math.fabs()`, sign tracking |
| `triangle_rounds.py` | Calculates how many laps around a 90-unit park perimeter are needed to cover a 560-unit run distance. | `while` loops, accumulators |
| `num_digits.py` | Classifies a non-negative integer (`0–999`) as a single-, two-, or three-digit number. | `if / elif / else`, input validation loops |
| `rooter.py` | Prompts for an integer and prints its square root. | Standard library (`math.sqrt`), user input |
| `cuber.py` | Prompts for an integer and calculates its cube. | Arithmetic expressions, f-strings |
| `sq_side.py` | Computes the side length of a square from a validated positive perimeter. | `while` validation, float division |

### Unit Conversions
| Script | Description | Key Concepts |
| :--- | :--- | :--- |
| `temp_conv.py` | Prints a formatted conversion table from `0°F` to `99°F` into Celsius. | `range()`, string alignment & float formatting (`:<3`, `:>6.2f`) |
| `feet_yards_miles.py` | Converts a non-negative distance between feet, yards, and miles. | Conditional branching, unit conversion math |

### Strings & ASCII Patterns
| Script | Description | Key Concepts |
| :--- | :--- | :--- |
| `pattern.py` | Renders geometric ASCII patterns (`z_print`, `triangle`, `alt_squares`, and an inverted hollow `diamond`). | Nested loops, XOR (`^`) logic, Manhattan distance bounds |
| `acrostic.py` | Displays a multi-line verse and extracts the hidden vertical word (`PEACE`) from uppercase characters. | Lists, string iteration, `isupper()`, `isalpha()`, sets |

## Getting Started

### Prerequisites
- Python 3.x (uses only the Python standard library—no external dependencies required)

### Running Any Script
```bash
git clone https://github.com/BehavingSundew/Python_Fundamentals.git
cd Python_Fundamentals/src/<directory_name>
python3 <file_name>
