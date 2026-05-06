#!/usr/bin/env python3
"""
Advanced Calculator
A comprehensive calculator with basic operations, summations, integration, 
polynomial solving (up to 4th degree), and matrix operations.
"""

import numpy as np
from numpy.polynomial import polynomial as P
from scipy.integrate import quad
from scipy.optimize import fsolve
import sympy as sp


# ==================== BASIC OPERATIONS ====================

def add(x, y):
    """Add two numbers"""
    return x + y


def subtract(x, y):
    """Subtract two numbers"""
    return x - y


def multiply(x, y):
    """Multiply two numbers"""
    return x * y


def divide(x, y):
    """Divide two numbers"""
    if y == 0:
        return "Error: Cannot divide by zero"
    return x / y


def power(x, y):
    """Raise x to the power of y"""
    return x ** y


# ==================== SUMMATION ====================

def summation(start, end, term_func=None):
    """
    Calculate summation from start to end
    term_func: optional function to apply to each term
    """
    if term_func is None:
        # Simple summation of integers
        return sum(range(start, end + 1))
    else:
        # Summation with custom function
        return sum(term_func(i) for i in range(start, end + 1))


# ==================== INTEGRATION ====================

def integration(func_str, a, b):
    """
    Calculate definite integral of a function from a to b
    func_str: string representation of function (e.g., 'x**2 + 2*x')
    """
    try:
        # Convert string to lambda function
        func = lambda x: eval(func_str)
        result, error = quad(func, a, b)
        return result, error
    except Exception as e:
        return f"Error: {str(e)}"


# ==================== POLYNOMIAL SOLVER ====================

def solve_polynomial(coefficients):
    """
    Solve polynomial equation up to 4th degree
    coefficients: list of coefficients [a0, a1, a2, a3, a4] for a0 + a1*x + a2*x^2 + a3*x^3 + a4*x^4 = 0
    """
    if len(coefficients) > 5:
        return "Error: Only polynomials up to 4th degree are supported"
    
    try:
        # Reverse for numpy (expects highest degree first)
        roots = np.roots(coefficients[::-1])
        return roots
    except Exception as e:
        return f"Error: {str(e)}"


def polynomial_evaluation(coefficients, x_value):
    """
    Evaluate polynomial at a specific value
    coefficients: list of coefficients [a0, a1, a2, a3, a4] for a0 + a1*x + a2*x^2 + a3*x^3 + a4*x^4
    """
    try:
        result = sum(coeff * (x_value ** i) for i, coeff in enumerate(coefficients))
        return result
    except Exception as e:
        return f"Error: {str(e)}"


# ==================== MATRIX OPERATIONS ====================

def matrix_addition(matrix_a, matrix_b):
    """Add two matrices"""
    try:
        A = np.array(matrix_a)
        B = np.array(matrix_b)
        if A.shape != B.shape:
            return "Error: Matrices must have the same dimensions"
        return (A + B).tolist()
    except Exception as e:
        return f"Error: {str(e)}"


def matrix_subtraction(matrix_a, matrix_b):
    """Subtract matrix B from matrix A"""
    try:
        A = np.array(matrix_a)
        B = np.array(matrix_b)
        if A.shape != B.shape:
            return "Error: Matrices must have the same dimensions"
        return (A - B).tolist()
    except Exception as e:
        return f"Error: {str(e)}"


def matrix_multiplication(matrix_a, matrix_b):
    """Multiply two matrices"""
    try:
        A = np.array(matrix_a)
        B = np.array(matrix_b)
        if A.shape[1] != B.shape[0]:
            return f"Error: Cannot multiply matrices with shapes {A.shape} and {B.shape}"
        return np.dot(A, B).tolist()
    except Exception as e:
        return f"Error: {str(e)}"


def matrix_scalar_multiply(matrix, scalar):
    """Multiply matrix by a scalar"""
    try:
        A = np.array(matrix)
        return (A * scalar).tolist()
    except Exception as e:
        return f"Error: {str(e)}"


def matrix_transpose(matrix):
    """Transpose a matrix"""
    try:
        A = np.array(matrix)
        return A.T.tolist()
    except Exception as e:
        return f"Error: {str(e)}"


def matrix_determinant(matrix):
    """Calculate determinant of a square matrix"""
    try:
        A = np.array(matrix)
        if A.shape[0] != A.shape[1]:
            return "Error: Determinant only defined for square matrices"
        return float(np.linalg.det(A))
    except Exception as e:
        return f"Error: {str(e)}"


def matrix_inverse(matrix):
    """Calculate inverse of a square matrix"""
    try:
        A = np.array(matrix)
        if A.shape[0] != A.shape[1]:
            return "Error: Inverse only defined for square matrices"
        det = np.linalg.det(A)
        if abs(det) < 1e-10:
            return "Error: Matrix is singular (determinant is zero)"
        return np.linalg.inv(A).tolist()
    except Exception as e:
        return f"Error: {str(e)}"


def matrix_rank(matrix):
    """Calculate rank of a matrix"""
    try:
        A = np.array(matrix)
        return int(np.linalg.matrix_rank(A))
    except Exception as e:
        return f"Error: {str(e)}"


# ==================== MENU FUNCTIONS ====================

def basic_operations_menu():
    """Menu for basic arithmetic operations"""
    print("\n" + "=" * 40)
    print("       BASIC OPERATIONS")
    print("=" * 40)
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    print("6. Back to main menu")
    print("-" * 40)

    choice = input("Enter choice (1-6): ").strip()

    if choice == '6':
        return

    if choice in ('1', '2', '3', '4', '5'):
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == '1':
                print(f"\n{num1} + {num2} = {add(num1, num2)}")
            elif choice == '2':
                print(f"\n{num1} - {num2} = {subtract(num1, num2)}")
            elif choice == '3':
                print(f"\n{num1} × {num2} = {multiply(num1, num2)}")
            elif choice == '4':
                result = divide(num1, num2)
                print(f"\n{num1} ÷ {num2} = {result}")
            elif choice == '5':
                print(f"\n{num1} ^ {num2} = {power(num1, num2)}")

        except ValueError:
            print("Invalid input! Please enter valid numbers.")
    else:
        print("Invalid choice!")


def summation_menu():
    """Menu for summation operations"""
    print("\n" + "=" * 40)
    print("       SUMMATION")
    print("=" * 40)
    print("1. Sum of integers (a to b)")
    print("2. Custom summation with formula")
    print("3. Back to main menu")
    print("-" * 40)

    choice = input("Enter choice (1-3): ").strip()

    if choice == '1':
        try:
            start = int(input("Enter start number: "))
            end = int(input("Enter end number: "))
            result = summation(start, end)
            print(f"\nSum from {start} to {end} = {result}")
        except ValueError:
            print("Invalid input!")

    elif choice == '2':
        try:
            start = int(input("Enter start number: "))
            end = int(input("Enter end number: "))
            formula = input("Enter formula (use 'i' as variable, e.g., 'i**2' for sum of squares): ")
            term_func = lambda i: eval(formula)
            result = summation(start, end, term_func)
            print(f"\nSum of {formula} from {start} to {end} = {result}")
        except Exception as e:
            print(f"Error: {str(e)}")

    elif choice != '3':
        print("Invalid choice!")


def integration_menu():
    """Menu for integration operations"""
    print("\n" + "=" * 40)
    print("       INTEGRATION (Definite Integral)")
    print("=" * 40)
    print("Examples: x**2, sin(x), exp(x), sqrt(x)")
    print("-" * 40)

    try:
        func_str = input("Enter function (use 'x' as variable): ")
        a = float(input("Enter lower bound: "))
        b = float(input("Enter upper bound: "))
        
        result = integration(func_str, a, b)
        if isinstance(result, tuple):
            integral_value, error = result
            print(f"\n∫[{a} to {b}] {func_str} dx = {integral_value}")
            print(f"Estimated error: {error}")
        else:
            print(f"\n{result}")

    except ValueError:
        print("Invalid input!")
    except Exception as e:
        print(f"Error: {str(e)}")


def polynomial_menu():
    """Menu for polynomial operations"""
    print("\n" + "=" * 40)
    print("       POLYNOMIAL SOLVER (up to 4th degree)")
    print("=" * 40)
    print("1. Solve polynomial equation")
    print("2. Evaluate polynomial at x value")
    print("3. Back to main menu")
    print("-" * 40)
    print("Format: [a0, a1, a2, a3, a4] for a0 + a1*x + a2*x^2 + a3*x^3 + a4*x^4 = 0")
    print("-" * 40)

    choice = input("Enter choice (1-3): ").strip()

    if choice == '1':
        try:
            coeff_str = input("Enter coefficients as comma-separated values: ")
            coefficients = [float(x.strip()) for x in coeff_str.split(',')]
            roots = solve_polynomial(coefficients)
            print(f"\nRoots of polynomial:")
            for i, root in enumerate(roots):
                if isinstance(root, complex):
                    print(f"  Root {i+1}: {root.real:.6f} + {root.imag:.6f}i")
                else:
                    print(f"  Root {i+1}: {root:.6f}")
        except Exception as e:
            print(f"Error: {str(e)}")

    elif choice == '2':
        try:
            coeff_str = input("Enter coefficients as comma-separated values: ")
            coefficients = [float(x.strip()) for x in coeff_str.split(',')]
            x_val = float(input("Enter x value to evaluate: "))
            result = polynomial_evaluation(coefficients, x_val)
            print(f"\nP({x_val}) = {result}")
        except Exception as e:
            print(f"Error: {str(e)}")

    elif choice != '3':
        print("Invalid choice!")


def matrix_menu():
    """Menu for matrix operations"""
    print("\n" + "=" * 40)
    print("       MATRIX OPERATIONS")
    print("=" * 40)
    print("1. Matrix Addition")
    print("2. Matrix Subtraction")
    print("3. Matrix Multiplication")
    print("4. Scalar Multiplication")
    print("5. Transpose")
    print("6. Determinant")
    print("7. Inverse")
    print("8. Rank")
    print("9. Back to main menu")
    print("-" * 40)

    choice = input("Enter choice (1-9): ").strip()

    if choice == '1':
        try:
            print("Enter Matrix A (rows separated by semicolon, values by comma):")
            print("Example: 1,2;3,4")
            matrix_a = [list(map(float, row.split(','))) for row in input().split(';')]
            print("Enter Matrix B:")
            matrix_b = [list(map(float, row.split(','))) for row in input().split(';')]
            result = matrix_addition(matrix_a, matrix_b)
            print(f"\nA + B =")
            for row in result:
                print([f"{val:.4f}" for val in row])
        except Exception as e:
            print(f"Error: {str(e)}")

    elif choice == '2':
        try:
            print("Enter Matrix A (rows separated by semicolon, values by comma):")
            matrix_a = [list(map(float, row.split(','))) for row in input().split(';')]
            print("Enter Matrix B:")
            matrix_b = [list(map(float, row.split(','))) for row in input().split(';')]
            result = matrix_subtraction(matrix_a, matrix_b)
            print(f"\nA - B =")
            for row in result:
                print([f"{val:.4f}" for val in row])
        except Exception as e:
            print(f"Error: {str(e)}")

    elif choice == '3':
        try:
            print("Enter Matrix A (rows separated by semicolon, values by comma):")
            matrix_a = [list(map(float, row.split(','))) for row in input().split(';')]
            print("Enter Matrix B:")
            matrix_b = [list(map(float, row.split(','))) for row in input().split(';')]
            result = matrix_multiplication(matrix_a, matrix_b)
            print(f"\nA × B =")
            for row in result:
                print([f"{val:.4f}" for val in row])
        except Exception as e:
            print(f"Error: {str(e)}")

    elif choice == '4':
        try:
            print("Enter Matrix (rows separated by semicolon, values by comma):")
            matrix = [list(map(float, row.split(','))) for row in input().split(';')]
            scalar = float(input("Enter scalar value: "))
            result = matrix_scalar_multiply(matrix, scalar)
            print(f"\n{scalar} × Matrix =")
            for row in result:
                print([f"{val:.4f}" for val in row])
        except Exception as e:
            print(f"Error: {str(e)}")

    elif choice == '5':
        try:
            print("Enter Matrix (rows separated by semicolon, values by comma):")
            matrix = [list(map(float, row.split(','))) for row in input().split(';')]
            result = matrix_transpose(matrix)
            print(f"\nTranspose =")
            for row in result:
                print([f"{val:.4f}" for val in row])
        except Exception as e:
            print(f"Error: {str(e)}")

    elif choice == '6':
        try:
            print("Enter Matrix (rows separated by semicolon, values by comma):")
            matrix = [list(map(float, row.split(','))) for row in input().split(';')]
            result = matrix_determinant(matrix)
            print(f"\nDeterminant = {result:.6f}")
        except Exception as e:
            print(f"Error: {str(e)}")

    elif choice == '7':
        try:
            print("Enter Matrix (rows separated by semicolon, values by comma):")
            matrix = [list(map(float, row.split(','))) for row in input().split(';')]
            result = matrix_inverse(matrix)
            if isinstance(result, str):
                print(f"\n{result}")
            else:
                print(f"\nInverse =")
                for row in result:
                    print([f"{val:.4f}" for val in row])
        except Exception as e:
            print(f"Error: {str(e)}")

    elif choice == '8':
        try:
            print("Enter Matrix (rows separated by semicolon, values by comma):")
            matrix = [list(map(float, row.split(','))) for row in input().split(';')]
            result = matrix_rank(matrix)
            print(f"\nRank = {result}")
        except Exception as e:
            print(f"Error: {str(e)}")

    elif choice != '9':
        print("Invalid choice!")


def main():
    """Main function to run the calculator"""
    print("\n" + "=" * 40)
    print("     ADVANCED CALCULATOR")
    print("=" * 40)

    while True:
        print("\n" + "=" * 40)
        print("          MAIN MENU")
        print("=" * 40)
        print("1. Basic Operations")
        print("2. Summation")
        print("3. Integration")
        print("4. Polynomial Solver")
        print("5. Matrix Operations")
        print("6. Exit")
        print("-" * 40)

        choice = input("Enter choice (1-6): ").strip()

        if choice == '1':
            basic_operations_menu()
        elif choice == '2':
            summation_menu()
        elif choice == '3':
            integration_menu()
        elif choice == '4':
            polynomial_menu()
        elif choice == '5':
            matrix_menu()
        elif choice == '6':
            print("\nThank you for using the Advanced Calculator. Goodbye!")
            break
        else:
            print("Invalid choice! Please select a valid option (1-6).")


if __name__ == "__main__":
    main()
