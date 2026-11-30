# Insurance Premium Bands – Notes and Test Cases

## Run

```bash
python Insurance_Premium_Bands.py
```

## Rule assumptions

The task does not provide premium rates, BMI loading percentages or age bands. This exercise uses:

- BMI = weight (kg) / height² (m).
- BMI: underweight below 18.5 (5% loading); normal 18.5–24.99 (0%); overweight 25–29.99 (10%); obese 30 or above (20%).
- Smoker loading: 25%.
- Age bands: 18–30 (Rs. 5,000 base), 31–45 (Rs. 7,000), 46–60 (Rs. 9,500). Outside 18–60 is ineligible.
- Policy term: 10 years (base), 20 years (base × 1.20), 30 years (base × 1.40).
- Final premium = base premium × (1 + BMI loading + smoker loading).

These are programming-exercise assumptions, not real insurance pricing advice.

## Eight applicant test cases

| Applicant | Age | Weight kg | Height m | Smoker | Term | Expected result |
|---|---:|---:|---:|---|---:|---|
| Asha | 25 | 60 | 1.65 | No | 10 | Normal BMI; Rs. 5,000.00 |
| Bala | 34 | 82 | 1.75 | Yes | 20 | Overweight; Rs. 11,340.00 |
| Charan | 47 | 95 | 1.70 | No | 20 | Obese; Rs. 13,680.00 |
| Divya | 55 | 52 | 1.62 | No | 30 | Normal; Rs. 13,300.00 |
| Ezhil | 29 | 48 | 1.70 | Yes | 10 | Underweight; Rs. 6,500.00 |
| Farah | 68 | 70 | 1.65 | No | 10 | Ineligible age |
| Gokul | 41 | 105 | 1.80 | Yes | 30 | Obese; Rs. 14,210.00 |
| Hari | 38 | 0 | 1.72 | No | 20 | Invalid weight |

## Edge cases and operator precedence

- `int("35")` succeeds and returns integer `35`.
- `int("abc")` raises `ValueError` because the text is not an integer.
- `int("")` raises `ValueError` because the string is empty. The program catches both errors and continues.
- `height ** 2` is evaluated before division in the BMI formula.
- In the eligibility condition, comparisons are evaluated before `and`; all conditions must be true.
- Parentheses in `base * (1 + bmi_loading + smoker_loading)` group the combined loading before multiplication.

Batch validation uses `break` at the first invalid applicant; the `for-else` message appears only if all eight applicants pass.
