applicants: list[dict] = [
    {"name": "Asha", "age": 25, "weight": 60, "height": 1.65, "smoker": False, "term": 10},
    {"name": "Bala", "age": 34, "weight": 82, "height": 1.75, "smoker": True, "term": 20},
    {"name": "Charan", "age": 47, "weight": 95, "height": 1.70, "smoker": False, "term": 20},
    {"name": "Divya", "age": 55, "weight": 52, "height": 1.62, "smoker": False, "term": 30},
    {"name": "Ezhil", "age": 29, "weight": 48, "height": 1.70, "smoker": True, "term": 10},
    {"name": "Farah", "age": 68, "weight": 70, "height": 1.65, "smoker": False, "term": 10},
    {"name": "Gokul", "age": 41, "weight": 105, "height": 1.80, "smoker": True, "term": 30},
    {"name": "Hari", "age": 38, "weight": 0, "height": 1.72, "smoker": False, "term": 20}
]


def get_bmi_loading(bmi: float) -> tuple[str, float]:
    if bmi < 18.5:
        category: str = "Underweight"
        loading: float = 0.05
    else:
        if bmi < 25:
            category = "Normal"
            loading = 0.00
        else:
            if bmi < 30:
                category = "Overweight"
                loading = 0.10
            else:
                category = "Obese"
                loading = 0.20
    return category, loading


def get_base_premium(age: int, term: int) -> float:
    match age:
        case age if 18 <= age <= 30:
            base: float = 5000.0
        case age if 31 <= age <= 45:
            base = 7000.0
        case age if 46 <= age <= 60:
            base = 9500.0
        case _:
            return 0.0

    match term:
        case term if term == 10:
            return base
        case term if term == 20:
            return base * 1.20
        case term if term == 30:
            return base * 1.40
        case _:
            return 0.0


def calculate_premium(person: dict) -> tuple[float, str, float]:
    age: int = person["age"]
    weight: float = person["weight"]
    height: float = person["height"]
    term: int = person["term"]
    smoker: bool = person["smoker"]

    if age < 18 or age > 60 or weight <= 0 or height <= 0 or term not in (10, 20, 30):
        raise ValueError("Invalid age, body measurement or policy term.")

    bmi: float = weight / (height ** 2)
    bmi_category: str
    bmi_loading: float
    bmi_category, bmi_loading = get_bmi_loading(bmi)

    base: float = get_base_premium(age, term)
    smoker_loading: float = 0.25 if smoker else 0.0

    # Precedence: height ** 2 is evaluated before division; comparisons before and/or;
    # multiplication before addition; parentheses group the total loading.
    if age >= 18 and age <= 60 and weight > 0 and height > 0 and term in (10, 20, 30):
        final_premium: float = base * (1 + bmi_loading + smoker_loading)
    else:
        final_premium = 0.0

    return bmi, bmi_category, final_premium


def main() -> None:
    print(f"INSURANCE PREMIUM BANDS")
    print(f"{'Applicant':<12}{'BMI':>8}{'BMI Band':>15}{'Premium (Rs.)':>18}")

    for person in applicants:
        try:
            bmi: float
            category: str
            premium: float
            bmi, category, premium = calculate_premium(person)
            print(f"{person['name']:<12}{bmi:>8.2f}{category:>15}{premium:>18.2f}")
        except ValueError as error:
            print(f"{person['name']:<12}{'N/A':>8}{'Invalid':>15}  {error}")

    print(f"\nBATCH VALIDATION")
    for person in applicants:
        if person["age"] < 18 or person["age"] > 60 or person["weight"] <= 0 or person["height"] <= 0:
            print(f"Batch stopped: {person['name']} is ineligible.")
            break
    else:
        print(f"All eight applicants passed batch validation.")

    print(f"\nTYPE CONVERSION EXAMPLES")
    try:
        age: int = int("35")
        print(f"String '35' converted to integer: {age}")
    except ValueError as error:
        print(f"Conversion failed: {error}")

    for value in ("abc", ""):
        try:
            converted_age: int = int(value)
            print(f"Converted value: {converted_age}")
        except ValueError:
            print(f"int({value!r}) raises ValueError; invalid or empty text cannot become an integer.")


if __name__ == "__main__":
    main()
