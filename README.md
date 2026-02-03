# Compiler-Design-Lexical-Analyzer-1
lab-1
# Regular Expression Lexical Analyzer

This is a simple **Lexical Analyzer for Regular Expressions** implemented in **Python** as part of a **Compiler Design lab exercise**.

The program takes a regular expression as input and converts it into a list of **lexical tokens**.

---

## Features
- Identifies literals and regex operators
- Single-file Python implementation
- No external libraries required
- Can be run in online Python compilers

---

## Tokens Supported
- Literals (`a`, `b`, `0–9`)
- `|` (Union)
- `*` (Kleene Star)
- `+` (One or more)
- `?` (Optional)
- `(` `)` (Parentheses)
- `.` (Dot)
- Character classes (`[a-z]`)
- Escaped characters (`\*`, `\|`)

---

## How to Run
```bash
python analyze.py
