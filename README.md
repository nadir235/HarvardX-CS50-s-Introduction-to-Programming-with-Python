# Scientific Calculator

## Video Demo
[Watch here](https://youtu.be/bl8hiBuvSTw)

## Description
This project is a command-line based Scientific Calculator written in Python as part of the final project for Harvard’s CS50P course. It is designed to perform a range of mathematical operations, including basic arithmetic, power functions, square root calculations, and base-10 logarithms. The calculator is interactive, user-friendly, and built with modular functions to ensure clarity, maintainability, and testability.

The calculator begins with a welcome message and presents users with a menu of eight options. These include addition, subtraction, multiplication, division, exponentiation, square root, logarithm, and an option to exit the program. Users can select an operation by entering the corresponding number. Based on the selection, the program prompts for one or two numeric inputs and returns the result of the computation.

Each operation is implemented as a separate function, allowing for clean separation of logic and easy unit testing. For example, the `add(x, y)` function returns the sum of two numbers, while `sqrt(x)` checks for negative input and returns an error message if the square root is undefined. This modular design ensures that each function can be tested independently and reused as needed.

The calculator includes robust error handling. It checks for invalid numeric inputs using `try-except` blocks and prevents operations like division by zero or logarithms of non-positive numbers. These safeguards make the calculator reliable and prevent unexpected crashes during runtime.

To validate the correctness of the calculator, a separate test suite is provided in `test_project.py`. This file uses the `pytest` framework to test each function with both typical and edge-case inputs. For example, `test_divide()` checks both valid division and division by zero, while `test_log10()` verifies behavior for positive and zero inputs. These tests ensure that the calculator behaves as expected and handles errors gracefully.

The project does not rely on any external libraries beyond Python’s built-in `math` module. As such, the `requirements.txt` file is included but remains empty, indicating that no additional installations are necessary. This makes the calculator lightweight and easy to run on any system with Python installed.

To run the calculator, users can simply execute `project.py` in a terminal. The program will continue running until the user chooses to exit. To run the tests, users can execute `pytest test_project.py` to verify that all functions are working correctly.

This project demonstrates the application of core Python concepts such as functions, loops, conditionals, error handling, and testing. It reflects a thoughtful approach to software design, emphasizing clarity, modularity, and user experience. The calculator is not only functional but also serves as a foundation for future enhancements, such as adding trigonometric functions, memory storage, or a graphical user interface.



### Features

- Input validation for numeric values
- Error handling for division by zero, negative square roots, and invalid logarithmic inputs
- Modular design with reusable functions
- Pytest-based test suite for core functions

### How to Run

```bash
python project.py

### How to Test

```bash
pytest test_project.py
