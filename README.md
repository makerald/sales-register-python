# Café Andrómeda sales register (Python)

Command-line program to record the daily sales of a small coffee shop. The host enters each order and the program calculates subtotals and the day's total, checking every entry to avoid capture errors.

Final project for the Programming Fundamentals course at Universidad Tecmilenio. I started from a flowchart and pseudocode, and the program grew over four activities: conditions and loops, then functions, then tests, and finally saving to a file.

## What it does

1. Register an order (product, quantity and unit price; it calculates the subtotal)
2. Show all orders in a table
3. Show the running total for the day
4. Save the orders to `pedidos.json`
5. Load the orders from `pedidos.json`
6. Close the day, with the option to save before exiting

Every input is validated. Product names cannot be empty or contain symbols such as `@` or `#` (checked with a regular expression), quantities must be whole numbers above zero and prices must be positive. A missing or damaged JSON file is handled with a message instead of a crash.

## How to run

Requires Python 3.

```bash
python cafe_andromeda.py
```

`pedidos.json` contains sample orders you can load with option 5.

## Files

- `cafe_andromeda.py`: the program
- `pedidos.json`: sample data
- `docs/flowchart.png` and `docs/pseudocode_RegistroVentas.psc`: the first design, made before writing the code (the pseudocode is for PSeInt)
