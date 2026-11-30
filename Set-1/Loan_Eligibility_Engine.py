applicants: list[dict] = [
    {"id": 1, "name": "Asha", "age": 25, "income": 50000, "emi": 15000, "score": 780, "job": "Salaried", "loans": 1},
    {"id": 2, "name": "Bala", "age": 35, "income": 40000, "emi": 20000, "score": 720, "job": "Salaried", "loans": 1},
    {"id": 3, "name": "Charan", "age": 19, "income": 30000, "emi": 5000, "score": 750, "job": "Salaried", "loans": 0},
    {"id": 4, "name": "Divya", "age": 40, "income": 60000, "emi": 15000, "score": 710, "job": "Self-employed", "loans": 2},
    {"id": 5, "name": "Ezhil", "age": 30, "income": 50000, "emi": 10000, "score": 950, "job": "Salaried", "loans": 0},
    {"id": 6, "name": "Farah", "age": 45, "income": 70000, "emi": 10000, "score": 680, "job": "Unemployed", "loans": 0},
    {"id": 7, "name": "Gokul", "age": 50, "income": 80000, "emi": 20000, "score": 800, "job": "Salaried", "loans": 1},
    {"id": 8, "name": "Hari", "age": -5, "income": 40000, "emi": 5000, "score": 700, "job": "Salaried", "loans": 0},
    {"id": 9, "name": "Isha", "age": 28, "income": 0, "emi": 5000, "score": 700, "job": "Salaried", "loans": 0},
    {"id": 10, "name": "Jai", "age": 32, "income": 45000, "emi": 10000, "score": 600, "job": "Salaried", "loans": 3}
]


def get_credit_offer(score: int) -> tuple[str, float, str]:
    match score:
        case score if 750 <= score <= 900:
            return "Excellent", 8.5, "Premium Loan"
        case score if 700 <= score < 750:
            return "Good", 9.5, "Personal Loan"
        case score if 650 <= score < 700:
            return "Fair", 11.0, "Secured Loan"
        case _:
            return "Low", 0.0, "Not Eligible"


def process_applicants(data: list[dict], approval_limit: int) -> None:
    approvals: int = 0
    results: list[tuple] = []

    for applicant in data:
        age: int = applicant["age"]
        income: float = applicant["income"]
        emi: float = applicant["emi"]
        score: int = applicant["score"]
        loans: int = applicant["loans"]
        job: str = applicant["job"]

        if age < 0 or income <= 0 or not 300 <= score <= 900:
            print(f"{applicant['name']}: Invalid record - Skipped")
            continue

        reason: str = "Eligible"

        if age < 21 or age > 60:
            reason = "Age not eligible"
        elif emi < 0 or emi / income > 0.40:
            reason = "EMI ratio too high"
        elif score < 650:
            reason = "Low credit score"
        elif job not in ("Salaried", "Self-employed"):
            reason = "Employment not eligible"
        elif loans < 0 or loans > 2:
            reason = "Existing loan limit exceeded"

        if reason == "Eligible":
            decision: str = "APPROVED"
            approvals += 1
        else:
            decision = "REJECTED"

        band: str
        rate: float
        product: str
        band, rate, product = get_credit_offer(score)

        results.append((applicant["id"], applicant["name"], decision, band, rate, product))
        print(f"{applicant['name']}: {decision} - {reason}")

        if approvals >= approval_limit:
            print(f"Daily approval limit of {approval_limit} reached.")
            break
    else:
        print(f"All applicants processed. Approval limit not reached.")

    print(f"\n{'ID':<5}{'NAME':<12}{'DECISION':<12}{'CREDIT':<12}{'RATE':<8}{'PRODUCT'}")
    for row in results:
        print(f"{row[0]:<5}{row[1]:<12}{row[2]:<12}{row[3]:<12}{row[4]:<8}{row[5]}")


def main() -> None:
    print(f"LOAN ELIGIBILITY ENGINE")
    print(f"-----------------------")
    process_applicants(applicants, 2)

    print(f"\nLOOP ELSE DEMONSTRATION")
    process_applicants(applicants[1:2], 5)


if __name__ == "__main__":
    main()
