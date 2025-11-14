"""
APL Primitives Utility Module

This module provides utilities for working with APL (A Programming Language)
primitive functions and symbols.
"""


def apl_functions(functions):
    """
    Recursively outputs all unique primitive functions in the APL programming language.

    Args:
        functions (list): A list of APL primitive function symbols

    Returns:
        None: Prints each unique function to stdout

    Example:
        >>> primitives = ["+", "-", "×", "÷"]
        >>> apl_functions(primitives)
    """
    if len(functions) == 0:
        return
    else:
        unique_func = functions.pop()
        print(unique_func)
        apl_functions(functions)


# Comprehensive list of APL primitive functions
PRIMITIVE_FUNCTIONS = [
    # Arithmetic operators
    "+",      # Addition
    "-",      # Subtraction
    "×",      # Multiplication
    "÷",      # Division
    "|",      # Modulo/Absolute
    "*",      # Exponentiation
    "⌈",      # Maximum/Ceiling
    "⌊",      # Minimum/Floor

    # Comparison operators
    "<",      # Less than
    ">",      # Greater than
    "≤",      # Less than or equal
    "≥",      # Greater than or equal
    "=",      # Equal
    "≠",      # Not equal
    "≡",      # Identity/Match
    "≢",      # Not match/Tally

    # Logical operators
    "∧",      # Logical AND
    "∨",      # Logical OR
    "⍱",      # Logical NOR
    "⍲",      # Logical NAND

    # Array manipulation
    "⍳",      # Index generator
    "⍴",      # Shape/Reshape
    "⌽",      # Reverse
    "⊖",      # Reverse first
    "⍉",      # Transpose
    "↑",      # Take
    "↓",      # Drop
    "⊂",      # Enclose
    "⊃",      # Disclose/Pick
    "⊆",      # Nest
    "⌷",      # Index
    "∊",      # Membership/Enlist
    "⍷",      # Find
    "⍸",      # Where/Interval index

    # Set operations
    "∪",      # Union/Unique
    "∩",      # Intersection

    # Sorting
    "⍋",      # Grade up
    "⍒",      # Grade down

    # Reduction and scan
    "⊢",      # Right identity
    "⊣",      # Left identity

    # Mathematical functions
    "○",      # Circle functions (trig)
    "!",      # Binomial/Factorial
    "⌹",      # Matrix inverse/Matrix divide
    "⊤",      # Encode
    "⊥",      # Decode

    # String/Character operations
    "⍕",      # Format
    "⍎",      # Execute

    # Special symbols
    "←",      # Assignment
    "⎕",      # Quad (system)
    "⍺",      # Left argument
    "⍵",      # Right argument
    "⍺⍺",     # Left operand
    "⍵⍵",     # Right operand
    "⍶",      # Left operand (legacy)
    "⍹",      # Right operand (legacy)
    "∇",      # Function definition
    "⍝",      # Comment
    "⍞",      # Character input
    "⍬",      # Empty vector

    # Operators
    "⍤",      # Rank
    "⍥",      # Over
    "⍣",      # Power
    "⍨",      # Commute
    "⍩",      # (Reserved)
    "⍪",      # Catenate first
    "⍫",      # (Reserved)
    "∘",      # Compose
    "⌿",      # Reduce first
    "⍀",      # Scan first
]


def get_primitive_categories():
    """
    Returns a dictionary of APL primitives organized by category.

    Returns:
        dict: Dictionary with categories as keys and lists of primitives as values
    """
    return {
        "arithmetic": ["+", "-", "×", "÷", "|", "*", "⌈", "⌊"],
        "comparison": ["<", ">", "≤", "≥", "=", "≠", "≡", "≢"],
        "logical": ["∧", "∨", "⍱", "⍲"],
        "array_manipulation": ["⍳", "⍴", "⌽", "⊖", "⍉", "↑", "↓", "⊂", "⊃", "⊆", "⌷", "∊", "⍷", "⍸"],
        "set_operations": ["∪", "∩"],
        "sorting": ["⍋", "⍒"],
        "mathematical": ["○", "!", "⌹", "⊤", "⊥"],
        "string": ["⍕", "⍎"],
        "operators": ["⍤", "⍥", "⍣", "⍨", "⍩", "⍪", "⍫", "∘", "⌿", "⍀"],
        "special": ["←", "⎕", "⍺", "⍵", "⍺⍺", "⍵⍵", "⍶", "⍹", "∇", "⍝", "⍞", "⍬"]
    }


def print_primitives_by_category():
    """
    Prints all APL primitives organized by category.
    """
    categories = get_primitive_categories()

    for category, symbols in categories.items():
        print(f"\n{category.upper().replace('_', ' ')}:")
        print("-" * 40)
        for symbol in symbols:
            print(f"  {symbol}")


def count_primitives():
    """
    Returns the total count of unique APL primitive functions.

    Returns:
        int: Number of unique primitive functions
    """
    return len(PRIMITIVE_FUNCTIONS)


if __name__ == "__main__":
    print("APL Primitive Functions")
    print("=" * 50)
    print(f"Total primitives: {count_primitives()}\n")

    # Display by category
    print_primitives_by_category()

    # Recursive display
    print("\n\nRECURSIVE OUTPUT:")
    print("=" * 50)
    apl_functions(PRIMITIVE_FUNCTIONS.copy())
