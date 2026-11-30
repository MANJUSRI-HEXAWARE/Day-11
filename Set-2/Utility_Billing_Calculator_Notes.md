# Utility Billing Calculator – Notes and Test Values

## Run

```bash
python Utility_Billing_Calculator.py
```

The program prints a 12-month statement and a sample bill, then accepts readings until `q` is entered. The interactive readings use the domestic category, no late surcharge, and an online-payment rebate.

## Rates and assumptions

The task does not specify numeric rates, so these sample rates are used:

| Consumption slab | Rate per unit |
|---|---:|
| 0–100 | Rs. 1.50 |
| 101–200 | Rs. 2.50 |
| 201–400 | Rs. 4.00 |
| Above 400 | Rs. 6.00 |

Slab rates are progressive: each rate applies only to the units in that slab.

| Category | Fixed charge |
|---|---:|
| Domestic | Rs. 50 |
| Commercial | Rs. 150 |
| Industrial | Rs. 300 |

Late surcharge: 5% of energy charge plus fixed charge. Online rebate: 2% of the same subtotal. The final bill is subtotal + surcharge - rebate.

## Boundary test values

| Units | Expected energy charge |
|---:|---:|
| 100 | Rs. 150.00 |
| 101 | Rs. 152.50 |
| 200 | Rs. 400.00 |
| 201 | Rs. 404.00 |
| 400 | Rs. 1,200.00 |
| 401 | Rs. 1,206.00 |

## Sample interactive run

```text
Units (or q): 100
Total amount: Rs. 197.00

Units (or q): -5
Invalid reading: units cannot be negative.

Units (or q): abc
Invalid reading. Enter a number or q.

Units (or q): q
Reading entry stopped.
```

## Task coverage

- `if-elif`: progressive four-slab energy calculation.
- `match/case`: category fixed charges.
- Operator precedence: explicit parentheses for surcharge and rebate calculation.
- `for`: 12-month consumption statement.
- `while`: accepts readings until `q`; rejects invalid input.
- f-strings: formatted bill and statement output.
