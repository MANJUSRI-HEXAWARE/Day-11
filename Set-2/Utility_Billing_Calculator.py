def calculate_energy_charge(units: float) -> float:
    if units < 0:
        raise ValueError("Units cannot be negative.")
    if units <= 100:
        charge: float = units * 1.50
    elif units <= 200:
        charge = 100 * 1.50 + (units - 100) * 2.50
    elif units <= 400:
        charge = 100 * 1.50 + 100 * 2.50 + (units - 200) * 4.00
    else:
        charge = 100 * 1.50 + 100 * 2.50 + 200 * 4.00 + (units - 400) * 6.00
    return charge


def get_fixed_charge(category: str) -> float:
    match category.lower():
        case "domestic":
            return 50.00
        case "commercial":
            return 150.00
        case "industrial":
            return 300.00
        case _:
            raise ValueError("Category must be domestic, commercial or industrial.")


def calculate_bill(units: float, category: str, late: bool, online: bool) -> tuple[float, float, float, float, float]:
    energy: float = calculate_energy_charge(units)
    fixed: float = get_fixed_charge(category)
    subtotal: float = energy + fixed
    surcharge: float = subtotal * 0.05 if late else 0.0
    rebate: float = subtotal * 0.02 if online else 0.0
    # Parentheses make the 5% late surcharge and 2% online rebate apply to the same subtotal.
    total: float = (subtotal + surcharge) - rebate
    return energy, fixed, surcharge, rebate, total


def print_bill(units: float, category: str, late: bool, online: bool) -> None:
    energy, fixed, surcharge, rebate, total = calculate_bill(units, category, late, online)
    print(f"\n{'UTILITY BILL':^42}")
    print(f"{'Consumption:':<22}{units:>10.2f} units")
    print(f"{'Category:':<22}{category.title():>20}")
    print(f"{'Energy charge:':<22}Rs. {energy:>15.2f}")
    print(f"{'Fixed charge:':<22}Rs. {fixed:>15.2f}")
    print(f"{'Late surcharge:':<22}Rs. {surcharge:>15.2f}")
    print(f"{'Online rebate:':<22}Rs. {rebate:>15.2f}")
    print(f"{'-' * 42}")
    print(f"{'Total amount:':<22}Rs. {total:>15.2f}")


def monthly_statement() -> None:
    monthly_units: list[float] = [85, 120, 175, 205, 250, 310, 390, 410, 160, 95, 220, 450]
    print(f"\n{'12-MONTH CONSUMPTION STATEMENT':^42}")
    print(f"{'Month':<12}{'Units':>12}{'Energy charge':>18}")
    for month, units in enumerate(monthly_units, start=1):
        charge: float = calculate_energy_charge(units)
        print(f"{month:<12}{units:>12.2f}{charge:>18.2f}")


def reading_loop() -> None:
    print(f"\nEnter electricity readings in units. Type q to stop.")
    while True:
        reading: str = input("Units (or q): ").strip().lower()
        if reading == "q":
            print(f"Reading entry stopped.")
            break
        try:
            units: float = float(reading)
            if units < 0:
                print(f"Invalid reading: units cannot be negative.")
                continue
            print_bill(units, "domestic", False, True)
        except ValueError:
            print(f"Invalid reading. Enter a number or q.")


def main() -> None:
    print(f"UTILITY BILLING CALCULATOR")
    print(f"--------------------------")
    monthly_statement()
    print_bill(250, "domestic", True, True)
    reading_loop()


if __name__ == "__main__":
    main()
