# Loan Eligibility Engine – Test Cases

| ID | Applicant | Test condition | Expected decision |
|---:|---|---|---|
| 1 | Asha | All rules satisfied | APPROVED |
| 2 | Bala | EMI is 50% of income | REJECTED – EMI ratio too high |
| 3 | Charan | Age below 21 | REJECTED – Age not eligible |
| 4 | Divya | Self-employed, valid details | APPROVED |
| 5 | Ezhil | Credit score 950 | INVALID – skipped |
| 6 | Farah | Unsupported employment type | REJECTED – Employment not eligible |
| 7 | Gokul | All rules satisfied | APPROVED if processed |
| 8 | Hari | Negative age | INVALID – skipped |
| 9 | Isha | Zero income | INVALID – skipped |
| 10 | Jai | Credit score 600 and 3 existing loans | REJECTED – Low credit score |

## Rule assumptions

- Age: 21–60 inclusive.
- EMI: maximum 40% of monthly income.
- Credit score: valid range 300–900; 650 or above is eligible.
- Credit bands: Excellent 750–900 (8.5%), Good 700–749 (9.5%), Fair 650–699 (11%); below 650 is not eligible.
- Employment: Salaried or Self-employed.
- Existing loans: maximum 2.
- Daily approval limit: 2.

These thresholds, except the age range, are assumptions for this programming exercise.

## Run

```bash
python Loan_Eligibility_Engine.py
```
