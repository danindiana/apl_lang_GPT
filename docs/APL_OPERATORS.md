# APL Operators Reference

This document provides a comprehensive reference for APL operators, organized by category.

## Arithmetic Operators

### Basic Arithmetic

| Symbol | Name | Monadic | Dyadic | Example |
|--------|------|---------|--------|---------|
| `+` | Plus | Conjugate | Addition | `3 + 4` → `7` |
| `-` | Minus | Negate | Subtraction | `-5` → `-5`, `10 - 3` → `7` |
| `×` | Times | Sign | Multiplication | `×¯3` → `-1`, `4 × 5` → `20` |
| `÷` | Divide | Reciprocal | Division | `÷4` → `0.25`, `20 ÷ 4` → `5` |
| `*` | Power | Exponential | Exponentiation | `*1` → `2.718`, `2 * 8` → `256` |
| `⌈` | Ceiling | Ceiling | Maximum | `⌈3.2` → `4`, `3 ⌈ 5` → `5` |
| `⌊` | Floor | Floor | Minimum | `⌊3.8` → `3`, `3 ⌊ 5` → `3` |
| `\|` | Magnitude | Absolute | Modulo/Residue | `\|¯5` → `5`, `7 \| 20` → `6` |

### Advanced Arithmetic

| Symbol | Name | Monadic | Dyadic | Example |
|--------|------|---------|--------|---------|
| `!` | Factorial | Factorial | Binomial | `!5` → `120`, `3 ! 7` → `35` |
| `○` | Pi Times | Pi times | Circular | `○1` → `3.14159`, `1 ○ 0.5` → `sin(0.5)` |
| `⌹` | Matrix Divide | Matrix Inverse | Matrix Divide | - |

## Comparison Operators

| Symbol | Name | Function | Example |
|--------|------|----------|---------|
| `<` | Less Than | Compare if less | `3 < 5` → `1` |
| `≤` | Less Or Equal | Compare if less or equal | `5 ≤ 5` → `1` |
| `=` | Equal | Test equality | `3 = 3` → `1` |
| `≥` | Greater Or Equal | Compare if greater or equal | `5 ≥ 3` → `1` |
| `>` | Greater Than | Compare if greater | `5 > 3` → `1` |
| `≠` | Not Equal | Test inequality | `3 ≠ 5` → `1` |
| `≡` | Match | Structural equality | `(1 2 3) ≡ (1 2 3)` → `1` |
| `≢` | Not Match/Tally | Structural inequality/Count | `≢(1 2 3)` → `3` |

## Logical Operators

| Symbol | Name | Monadic | Dyadic | Example |
|--------|------|---------|--------|---------|
| `∧` | And | - | Logical AND | `1 ∧ 0` → `0` |
| `∨` | Or | - | Logical OR | `1 ∨ 0` → `1` |
| `⍲` | Nand | - | Logical NAND | `1 ⍲ 1` → `0` |
| `⍱` | Nor | - | Logical NOR | `0 ⍱ 0` → `1` |
| `~` | Not | Logical NOT | Without | `~1` → `0`, `1 2 3 ~ 2` → `1 3` |

## Array Manipulation

### Shape and Restructuring

| Symbol | Name | Monadic | Dyadic | Example |
|--------|------|---------|--------|---------|
| `⍴` | Rho | Shape | Reshape | `⍴(1 2 3)` → `3`, `2 3 ⍴ ⍳6` → 2×3 matrix |
| `⍳` | Iota | Index Generator | Index Of | `⍳5` → `1 2 3 4 5` |
| `,` | Comma | Ravel | Catenate | `,2 3⍴⍳6` → `1 2 3 4 5 6` |
| `⍪` | Comma Bar | Table | Catenate First | - |
| `⌽` | Circle Stile | Reverse | Rotate | `⌽1 2 3` → `3 2 1` |
| `⊖` | Circle Bar | Reverse First | Rotate First | - |
| `⍉` | Circle Backslash | Transpose | - | `⍉2 3⍴⍳6` → 3×2 matrix |

### Selection and Partitioning

| Symbol | Name | Monadic | Dyadic | Example |
|--------|------|---------|--------|---------|
| `↑` | Up Arrow | Mix | Take | `↑(1 2)(3 4)` → matrix |
| `↓` | Down Arrow | Split | Drop | `↓2 3⍴⍳6` → nested |
| `⊂` | Left Shoe | Enclose | Partition | `⊂1 2 3` → `┌─────┐│1 2 3│└─────┘` |
| `⊃` | Right Shoe | First/Disclose | Pick | `⊃(1 2)(3 4)` → `1 2` |
| `⊆` | Subset | Nest | Partition | - |
| `/` | Slash | - | Replicate | `1 0 1/1 2 3` → `1 3` |
| `\\` | Backslash | - | Expand | `1 0 1\1 3` → `1 0 3` |

### Searching and Indexing

| Symbol | Name | Monadic | Dyadic | Example |
|--------|------|---------|--------|---------|
| `⌷` | Squad | - | Index | - |
| `⍸` | Iota Underbar | Where | Interval Index | `⍸1 0 1 0 1` → `1 3 5` |
| `∊` | Epsilon | Enlist | Membership | `3 ∊ 1 2 3 4` → `1` |
| `⍷` | Epsilon Underbar | - | Find | `'OR' ⍷ 'FLOOR'` → `0 0 0 1 0` |
| `⍋` | Grade Up | Grade Up | - | `⍋3 1 4 1 5` → `2 4 1 3 5` |
| `⍒` | Grade Down | Grade Down | - | `⍒3 1 4 1 5` → `5 3 1 2 4` |

## Set Operations

| Symbol | Name | Monadic | Dyadic | Example |
|--------|------|---------|--------|---------|
| `∪` | Union | Unique | Union | `∪1 2 2 3` → `1 2 3` |
| `∩` | Intersection | - | Intersection | `1 2 3 ∩ 2 3 4` → `2 3` |

## Encode/Decode

| Symbol | Name | Monadic | Dyadic | Example |
|--------|------|---------|--------|---------|
| `⊤` | Down Tack | - | Encode | `2 2 2 ⊤ 7` → `1 1 1` |
| `⊥` | Up Tack | - | Decode | `2 2 2 ⊥ 1 1 1` → `7` |

## Special Symbols

| Symbol | Name | Purpose | Example |
|--------|------|---------|---------|
| `←` | Left Arrow | Assignment | `X ← 5` |
| `→` | Right Arrow | Branch/Return | `→2` (goto line 2) |
| `⍝` | Lamp | Comment | `X ← 5 ⍝ assign 5` |
| `⍞` | Quote Quad | Character I/O | `⍞←'Enter: '` |
| `⎕` | Quad | Evaluated I/O | `⎕←5` outputs `5` |
| `⍬` | Zilde | Empty Vector | `X ← ⍬` |
| `∇` | Del | Function Definition | `∇R←Fn X` |

## Operators (Higher-Order Functions)

| Symbol | Name | Type | Description | Example |
|--------|------|------|-------------|---------|
| `/` | Slash | Monadic | Reduce | `+/1 2 3 4` → `10` |
| `\\` | Backslash | Monadic | Scan | `+\1 2 3 4` → `1 3 6 10` |
| `⌿` | Slash Bar | Monadic | Reduce First | - |
| `⍀` | Backslash Bar | Monadic | Scan First | - |
| `.` | Dot | Dyadic | Inner Product | `+.×` (matrix multiply) |
| `∘.` | Jot Dot | Dyadic | Outer Product | `∘.×` (outer product) |
| `∘` | Jot | Dyadic | Compose | `f∘g` |
| `⍨` | Commute | Monadic | Commute/Selfie | `÷⍨4` → `0.25` |
| `⍣` | Star Diaeresis | Dyadic | Power | `(+/)⍣2` (apply twice) |
| `⍤` | Rank | Dyadic | Rank | - |
| `⍥` | Over | Dyadic | Over | - |
| `@` | At | Dyadic | At | - |

## Special Variables

| Symbol | Name | Purpose |
|--------|------|---------|
| `⍺` | Alpha | Left function argument |
| `⍵` | Omega | Right function argument |
| `⍺⍺` | Alpha Alpha | Left operator operand |
| `⍵⍵` | Omega Omega | Right operator operand |
| `⎕IO` | Index Origin | Sets array indexing (0 or 1) |
| `⎕ML` | Migration Level | Compatibility setting |
| `⎕RL` | Random Link | Random number seed |

## Function Types

```mermaid
graph TD
    A[APL Functions] --> B[Primitive Functions]
    A --> C[Defined Functions]
    A --> D[Derived Functions]

    B --> B1[Scalar: + - × ÷]
    B --> B2[Mixed: ⍴ ⍳ ⌽]

    C --> C1[Direct: ∇...∇]
    C --> C2[Dfns: {...}]
    C --> C3[Tacit: Train]

    D --> D1[With Operators: +/]
    D --> D2[Composition: f∘g]

    style A fill:#e3f2fd
    style B fill:#fff3e0
    style C fill:#f3e5f5
    style D fill:#e8f5e9
```

## Argument Types

- **Monadic**: Single right argument (`⍵`)
  - Example: `-5` (negate)
- **Dyadic**: Left (`⍺`) and right (`⍵`) arguments
  - Example: `3 + 4` (addition)
- **Ambivalent**: Can be either monadic or dyadic
  - Example: `-` can be negate (monadic) or subtract (dyadic)

## Notes

1. **Array-oriented**: Most functions apply element-wise to arrays
2. **Right-to-left evaluation**: `3 + 4 × 5` → `3 + 20` → `23`
3. **No operator precedence**: All functions have equal precedence
4. **Stranding**: `1 2 3` creates a vector without explicit delimiters
5. **Axis operator**: `[N]` specifies which axis to operate on

## Resources

- Practice APL online: [TryAPL](https://tryapl.org/)
- Documentation: [APL Wiki](https://aplwiki.com/)
- Learn APL: [APL Quest](https://problems.tryapl.org/)
