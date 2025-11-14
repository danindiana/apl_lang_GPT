# Getting Started with APL

A beginner's guide to the APL programming language and using this repository.

## Table of Contents

1. [What is APL?](#what-is-apl)
2. [Setting Up Your Environment](#setting-up-your-environment)
3. [Basic Concepts](#basic-concepts)
4. [Using This Repository](#using-this-repository)
5. [Your First APL Programs](#your-first-apl-programs)
6. [Learning Path](#learning-path)

## What is APL?

APL (A Programming Language) is a unique programming language that:

- **Uses special symbols** instead of keywords
- **Operates on arrays** as fundamental data structures
- **Evaluates right-to-left** (unlike most languages)
- **Enables concise code** - complex operations in few characters
- **Supports interactive programming** through a REPL

### Example: Sum of 1 to 10

In Python:
```python
sum(range(1, 11))  # 55
```

In APL:
```apl
+/⍳10  ⍝ 55
```

## Setting Up Your Environment

### Option 1: Online (Recommended for Beginners)

Visit [TryAPL](https://tryapl.org/) - no installation required!

### Option 2: Dyalog APL (Desktop)

1. Download from [Dyalog APL](https://www.dyalog.com/download-zone.htm)
2. Install for your platform (Windows, macOS, Linux)
3. Launch the APL session

### Option 3: GNU APL (Open Source)

```bash
# Ubuntu/Debian
sudo apt-get install apl

# macOS
brew install gnu-apl

# Run
apl
```

## Basic Concepts

### 1. Scalars and Arrays

```apl
5           ⍝ Scalar (single number)
1 2 3       ⍝ Vector (1D array)
2 3⍴⍳6      ⍝ Matrix (2D array):
            ⍝ 1 2 3
            ⍝ 4 5 6
```

### 2. Right-to-Left Evaluation

```apl
3 + 4 × 5   ⍝ First: 4×5=20, Then: 3+20=23
```

No operator precedence - everything evaluates right-to-left!

### 3. Functions (Monadic and Dyadic)

**Monadic** (one argument on the right):
```apl
-5          ⍝ Negate: ¯5
⍳5          ⍝ Index generator: 1 2 3 4 5
```

**Dyadic** (two arguments, left and right):
```apl
3 + 4       ⍝ Addition: 7
2 3 ⍴ ⍳6    ⍝ Reshape: 2×3 matrix
```

### 4. Operators

Operators modify functions:

```apl
+/1 2 3 4   ⍝ Reduce with +: 10 (sum)
+\1 2 3 4   ⍝ Scan with +: 1 3 6 10 (running sum)
```

### 5. Comments

```apl
5 + 3       ⍝ This is a comment
```

## Using This Repository

### Directory Structure

```
apl_lang_GPT/
├── symbols/           # APL symbol references
│   ├── all_symbols.txt
│   └── all_symbols2.txt
├── examples/          # APL code examples
│   └── apl_output.txt
├── python/            # Python utilities
│   └── apl_primitives.py
└── docs/              # Documentation
    ├── APL_OPERATORS.md
    └── GETTING_STARTED.md
```

### Exploring Symbols

```bash
# View comprehensive symbol list
cat symbols/all_symbols.txt

# View APL code examples
cat examples/apl_output.txt
```

### Using Python Utilities

```bash
cd python
python3 apl_primitives.py
```

This will display all APL primitive functions organized by category.

## Your First APL Programs

### Example 1: Hello, World!

```apl
'Hello, World!'
```

APL outputs the value of expressions automatically!

### Example 2: Simple Arithmetic

```apl
5 + 3           ⍝ 8
10 - 4          ⍝ 6
3 × 7           ⍝ 21
15 ÷ 3          ⍝ 5
2 * 8           ⍝ 256
```

### Example 3: Arrays

```apl
⍳10             ⍝ 1 2 3 4 5 6 7 8 9 10
1 2 3 + 4 5 6   ⍝ 5 7 9 (element-wise)
2 × 1 2 3 4 5   ⍝ 2 4 6 8 10
```

### Example 4: Array Operations

```apl
+/⍳10           ⍝ Sum 1 to 10: 55
×/⍳5            ⍝ Factorial 5: 120
⌈/3 1 4 1 5     ⍝ Maximum: 5
⌊/3 1 4 1 5     ⍝ Minimum: 1
```

### Example 5: Matrix Operations

```apl
M ← 2 3 ⍴ ⍳6    ⍝ Create 2×3 matrix
                ⍝ 1 2 3
                ⍝ 4 5 6

⍴M              ⍝ Shape: 2 3
⍉M              ⍝ Transpose: 3×2 matrix
⌽M              ⍝ Reverse each row
,M              ⍝ Ravel (flatten): 1 2 3 4 5 6
```

### Example 6: Logical Operations

```apl
3 < 5           ⍝ 1 (true)
5 = 5           ⍝ 1 (true)
3 ≠ 5           ⍝ 1 (true)
1 ∧ 0           ⍝ 0 (false)
1 ∨ 0           ⍝ 1 (true)
```

### Example 7: Finding Elements

```apl
3 ∊ 1 2 3 4     ⍝ Membership: 1 (true)
1 2 3 4 ⍳ 3     ⍝ Index of: 3
⍸1 0 1 0 1      ⍝ Where: 1 3 5
```

### Example 8: Defining Functions

Traditional syntax:
```apl
∇ result ← Average values
  result ← (+/values) ÷ ≢values
∇

Average 1 2 3 4 5    ⍝ 3
```

Dfn (direct function) syntax:
```apl
Average ← {(+/⍵) ÷ ≢⍵}
Average 1 2 3 4 5    ⍝ 3
```

## Learning Path

### Week 1: Fundamentals
1. ✓ Learn basic arithmetic: `+ - × ÷ * ⌈ ⌊`
2. ✓ Understand arrays: `⍳ ⍴ ,`
3. ✓ Practice simple expressions

### Week 2: Array Manipulation
1. ✓ Selection: `↑ ↓ ⊂ ⊃`
2. ✓ Reshaping: `⍴ ⌽ ⍉`
3. ✓ Searching: `∊ ⍳ ⍸`

### Week 3: Operators
1. ✓ Reduce and scan: `/ \`
2. ✓ Inner and outer product: `. ∘.`
3. ✓ Other operators: `⍨ ⍣`

### Week 4: Functions
1. ✓ Define functions: `∇ ... ∇`
2. ✓ Dfns: `{ ... }`
3. ✓ Tacit programming

## Common Gotchas

### 1. Index Origin

APL can use 0-based or 1-based indexing:

```apl
⎕IO ← 1         ⍝ Set to 1-based (default in Dyalog)
⍳5              ⍝ 1 2 3 4 5

⎕IO ← 0         ⍝ Set to 0-based
⍳5              ⍝ 0 1 2 3 4
```

### 2. Evaluation Order

```apl
⍝ WRONG thinking (left-to-right):
2 + 3 × 4       ⍝ NOT (2+3)×4 = 20

⍝ CORRECT (right-to-left):
2 + 3 × 4       ⍝ 2+(3×4) = 14
```

### 3. Assignment vs Comparison

```apl
X ← 5           ⍝ Assignment (left arrow)
5 = 5           ⍝ Comparison (equals)
```

## Practice Problems

### Beginner
1. Create a vector of even numbers from 2 to 20
2. Find the sum of squares of 1 to 10
3. Create a 3×3 identity matrix

### Intermediate
1. Find all prime numbers up to 100
2. Calculate Fibonacci numbers
3. Transpose a nested array

### Solutions

```apl
⍝ 1. Even numbers 2 to 20
2×⍳10

⍝ 2. Sum of squares 1 to 10
+/(⍳10)*2

⍝ 3. Identity matrix
∘.=⍨⍳3
```

## Resources

### Online Resources
- [TryAPL](https://tryapl.org/) - Interactive APL in browser
- [APL Wiki](https://aplwiki.com/) - Comprehensive documentation
- [APL Cart](https://aplcart.info/) - Searchable phrase library
- [APL Quest](https://problems.tryapl.org/) - Practice problems

### Books
- "Mastering Dyalog APL" - Bernard Legrand
- "APL - An Interactive Approach" - Leonard Gilman & Allen Rose

### Video Tutorials
- Dyalog APL Tutorial Videos (YouTube)
- APL Cultivations (YouTube)

### Community
- [APL Orchard](https://apl.chat/) - APL chat room
- r/apljk - Reddit community
- Stack Overflow (tag: apl)

## Typing APL Symbols

### In Dyalog APL
- Backtick prefix mode: `` `a `` → α
- Use the language bar or keyboard layout

### Online (TryAPL)
- Click symbols from the toolbar
- Use keyboard shortcuts

### Custom Keyboard Layout
- Download APL keyboard layout for your OS
- Learn symbol positions (usually with Alt/Option key)

## Next Steps

1. **Work through examples** in `examples/apl_output.txt`
2. **Reference operators** in `docs/APL_OPERATORS.md`
3. **Experiment** with the Python utilities
4. **Practice daily** - APL rewards consistent practice
5. **Join the community** - Ask questions, share solutions

## Quick Reference Card

```mermaid
graph LR
    A[APL Basics] --> B[Scalars & Arrays]
    A --> C[Functions]
    A --> D[Operators]

    B --> B1[⍳ Index<br/>⍴ Shape<br/>, Catenate]

    C --> C1[+ - × ÷<br/>Arithmetic]
    C --> C2[< > = ≠<br/>Comparison]

    D --> D1[/ Reduce<br/>\ Scan<br/>¨ Each]

    style A fill:#e3f2fd,stroke:#1976d2,stroke-width:3px
    style B fill:#fff3e0,stroke:#f57c00
    style C fill:#f3e5f5,stroke:#7b1fa2
    style D fill:#e8f5e9,stroke:#388e3c
```

---

**Happy APL coding!** Remember: APL is about thinking in arrays, not loops. 🎯
