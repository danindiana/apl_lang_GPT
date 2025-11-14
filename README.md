# APL Language GPT

A comprehensive resource for the APL (A Programming Language) programming language, featuring symbol references, code examples, and utilities for working with APL primitives.

## Project Overview

This repository serves as a knowledge base for APL, one of the most elegant and concise programming languages, known for its unique symbolic notation and array-oriented approach to computation.

## Repository Structure

```mermaid
graph TD
    A[apl_lang_GPT] --> B[symbols/]
    A --> C[examples/]
    A --> D[python/]
    A --> E[docs/]

    B --> B1[all_symbols.txt]
    B --> B2[all_symbols2.txt]

    C --> C1[apl_output.txt]

    D --> D1[apl_primitives.py]

    E --> E1[APL_OPERATORS.md]
    E --> E2[GETTING_STARTED.md]

    style A fill:#e1f5ff,stroke:#0066cc,stroke-width:3px
    style B fill:#fff4e1,stroke:#ff9900
    style C fill:#e8f5e9,stroke:#4caf50
    style D fill:#f3e5f5,stroke:#9c27b0
    style E fill:#fce4ec,stroke:#e91e63
```

## APL Language Concepts

```mermaid
graph LR
    A[APL Language] --> B[Primitives]
    A --> C[Operators]
    A --> D[Functions]

    B --> B1[Arithmetic<br/>+ - × ÷ *]
    B --> B2[Comparison<br/>< > ≤ ≥ = ≠]
    B --> B3[Logical<br/>∧ ∨ ⍱ ⍲]
    B --> B4[Array<br/>⍳ ⍴ ⌽ ⍉]

    C --> C1[Monadic<br/>Single Argument]
    C --> C2[Dyadic<br/>Two Arguments]

    D --> D1[User Defined<br/>∇ ... ∇]
    D --> D2[Built-in<br/>⎕ Functions]

    style A fill:#4fc3f7,stroke:#01579b,stroke-width:3px
    style B fill:#81c784,stroke:#2e7d32
    style C fill:#ffb74d,stroke:#e65100
    style D fill:#ba68c8,stroke:#6a1b9a
```

## APL Symbol Categories

```mermaid
mindmap
  root((APL Symbols))
    Arithmetic Operators
      Addition +
      Subtraction -
      Multiplication ×
      Division ÷
      Exponentiation *
      Maximum ⌈
      Minimum ⌊
    Comparison Operators
      Less Than <
      Greater Than >
      Equality =
      Not Equal ≠
      Identity ≡
    Logical Operators
      And ∧
      Or ∨
      Nor ⍱
      Nand ⍲
    Array Manipulation
      Index Generator ⍳
      Reshape ⍴
      Reverse ⌽
      Transpose ⍉
      Grade Up ⍋
      Grade Down ⍒
    Special Symbols
      Assignment ←
      Execute ⍎
      Format ⍕
      Comment ⍝
      Quad ⎕
```

## Data Flow Architecture

```mermaid
flowchart TB
    subgraph Input
        A[APL Source Code]
        B[Symbol Definitions]
    end

    subgraph Processing
        C[Parse APL Syntax]
        D[Extract Primitives]
        E[Python Utilities]
    end

    subgraph Output
        F[Unique Primitives List]
        G[Symbol Reference]
        H[Code Examples]
    end

    A --> C
    B --> C
    C --> D
    D --> E
    E --> F
    E --> G
    E --> H

    style Input fill:#e3f2fd,stroke:#1976d2
    style Processing fill:#f3e5f5,stroke:#7b1fa2
    style Output fill:#e8f5e9,stroke:#388e3c
```

## File Relationships

```mermaid
graph TB
    A[all_symbols.txt] -->|Comprehensive<br/>Symbol List| D[Symbol Reference]
    B[all_symbols2.txt] -->|APL Function<br/>Generator| D
    C[apl_output.txt] -->|Examples &<br/>Code Snippets| E[Documentation]

    D --> F[Python Utilities]
    E --> F

    F -->|Generates| G[Unique Primitives]

    style A fill:#bbdefb,stroke:#1976d2
    style B fill:#c5cae9,stroke:#303f9f
    style C fill:#b2dfdb,stroke:#00796b
    style D fill:#fff9c4,stroke:#f57f17
    style E fill:#ffccbc,stroke:#e64a19
    style F fill:#d1c4e9,stroke:#512da8
    style G fill:#c8e6c9,stroke:#388e3c
```

## Project Workflow

```mermaid
sequenceDiagram
    participant U as User
    participant R as Repository
    participant P as Python Script
    participant A as APL Primitives

    U->>R: Access symbol files
    R->>U: Return symbol definitions
    U->>P: Run apl_functions()
    P->>A: Extract primitives
    A->>P: Return unique symbols
    P->>U: Output all primitives

    Note over U,A: Recursive extraction of<br/>all unique APL primitives
```

## Contents

### Symbol References
- **all_symbols.txt**: Comprehensive list of APL symbols with Unicode representations
- **all_symbols2.txt**: APL function demonstrating symbol list generation

### Code Examples
- **apl_output.txt**: Collection of APL code snippets including:
  - Recursive functions
  - Primitive operators documentation
  - Array manipulation examples
  - Python utility for extracting unique primitives

## APL Primitive Categories

### Arithmetic Operators
| Symbol | Operation | Description |
|--------|-----------|-------------|
| + | Addition | Adds two numbers or arrays |
| - | Subtraction | Subtracts two numbers or arrays |
| × | Multiplication | Multiplies two numbers or arrays |
| ÷ | Division | Divides two numbers or arrays |
| * | Exponentiation | Raises to power |
| ⌈ | Maximum | Returns maximum value |
| ⌊ | Minimum | Returns minimum value |

### Comparison Operators
| Symbol | Operation | Description |
|--------|-----------|-------------|
| < | Less Than | Compares if less than |
| > | Greater Than | Compares if greater than |
| ≤ | Less Than or Equal | Less than or equal comparison |
| ≥ | Greater Than or Equal | Greater than or equal comparison |
| = | Equality | Tests for equality |
| ≠ | Not Equal | Tests for inequality |
| ≡ | Identity | Structural equality |

### Logical Operators
| Symbol | Operation | Description |
|--------|-----------|-------------|
| ∧ | Logical And | Boolean AND operation |
| ∨ | Logical Or | Boolean OR operation |
| ⍱ | Logical Nor | Boolean NOR operation |
| ⍲ | Logical Nand | Boolean NAND operation |

### Array Manipulation
| Symbol | Operation | Description |
|--------|-----------|-------------|
| ⍳ | Index Generator | Generates index array |
| ⍴ | Reshape | Reshapes array dimensions |
| ⌽ | Reverse | Reverses array elements |
| ⊢ | Reduce | Reduces array with function |
| ⊣ | Expand | Expands array |
| ⍉ | Transpose | Transposes matrix |
| ⌹ | Matrix Inverse | Computes matrix inverse |
| ⍋ | Grade Up | Ascending sort indices |
| ⍒ | Grade Down | Descending sort indices |

### Special Symbols
| Symbol | Operation | Description |
|--------|-----------|-------------|
| ← | Assignment | Assigns value to variable |
| ⍎ | Execute | Executes string as code |
| ⍕ | Format | Formats data as string |
| ⍝ | Comment | Single-line comment |
| ⎕ | Quad | System functions/variables |

## Python Utilities

The repository includes Python code to work with APL primitives:

```python
def apl_functions(functions):
    """Recursively outputs all unique primitive functions in the APL programming language"""
    if len(functions) == 0:
        return
    else:
        unique_func = functions.pop()
        print(unique_func)
        apl_functions(functions)
```

This utility helps extract and display all unique primitive functions from the APL language.

## Getting Started

### Viewing Symbols
```bash
# View comprehensive symbol list
cat all_symbols.txt

# View APL function for symbol generation
cat all_symbols2.txt
```

### Exploring Examples
```bash
# View APL code examples and documentation
cat apl_output.txt
```

## Key Features

- **Comprehensive Symbol Reference**: Complete listing of APL primitive symbols
- **Code Examples**: Real APL code demonstrating various language features
- **Python Integration**: Utilities for working with APL primitives in Python
- **Documentation**: Detailed operator and function references

## APL Philosophy

APL embraces a unique philosophy:
- **Conciseness**: Express complex operations in minimal code
- **Array-Oriented**: Native support for multi-dimensional array operations
- **Symbolic**: Rich set of mathematical and logical symbols
- **Interactive**: REPL-driven development approach

## Resources

- APL symbols use Unicode characters from various blocks
- Operators can be monadic (one argument) or dyadic (two arguments)
- Functions in APL are defined using the `∇` (del) symbol
- System functions and variables are accessed via the `⎕` (quad) symbol

## Contributing

This repository serves as a learning resource and reference for APL programming. Contributions welcome for:
- Additional symbol definitions
- More code examples
- Improved documentation
- Python utilities for APL analysis

## License

Educational resource for APL programming language learning and reference.

---

**Note**: APL requires special font support to display symbols correctly. Ensure your environment supports APL Unicode characters for proper rendering.
