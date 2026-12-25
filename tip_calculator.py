
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


def round_money(amount):
    return amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def calculate_tip(bill_amount, tip_percentage):
    if bill_amount < 0 or tip_percentage < 0:
        raise ValueError("Amounts and tip percentage cannot be negative.")

    tip = bill_amount * tip_percentage / Decimal("100")
    return round_money(tip)


def split_bill(total_amount, number_of_people):
    if total_amount < 0:
        raise ValueError("Bill amount cannot be negative.")

    if number_of_people <= 0:
        raise ValueError("Number of people must be greater than zero.")

    total_paise = int(round_money(total_amount) * 100)

    share = total_paise // number_of_people
    remainder = total_paise % number_of_people

    shares = []

    for i in range(number_of_people):
        if i < remainder:
            shares.append(Decimal(share + 1) / 100)
        else:
            shares.append(Decimal(share) / 100)

    return shares


def get_decimal_input(message):
    while True:
        try:
            value = Decimal(input(message).strip())

            if not value.is_finite():
                print("Please enter a valid number.")
                continue

            if value < 0:
                print("Negative values are not allowed.")
                continue

            return value

        except InvalidOperation:
            print("Invalid input! Please enter a number.")


def main():
    print("=" * 40)
    print("       TIP & SPLIT CALCULATOR")
    print("=" * 40)

    bill_amount = get_decimal_input("Enter total bill amount (Rs.): ")

    print("\nChoose tip percentage:")
    print("1. 5%")
    print("2. 10%")
    print("3. 15%")
    print("4. 20%")
    print("5. Custom percentage")

    while True:
        choice = input("Enter your choice (1-5): ").strip()

        tip_options = {
            "1": Decimal("5"),
            "2": Decimal("10"),
            "3": Decimal("15"),
            "4": Decimal("20")
        }

        if choice in tip_options:
            tip_percentage = tip_options[choice]
            break

        elif choice == "5":
            tip_percentage = get_decimal_input(
                "Enter custom tip percentage: "
            )
            break

        else:
            print("Invalid choice! Please select 1-5.")

    while True:
        try:
            number_of_people = int(
                input("\nEnter number of people: ").strip()
            )

            if number_of_people <= 0:
                print("Number of people must be greater than zero.")
            else:
                break

        except ValueError:
            print("Please enter a valid whole number.")

    bill_amount = round_money(bill_amount)
    tip_amount = calculate_tip(bill_amount, tip_percentage)
    final_bill = bill_amount + tip_amount

    individual_shares = split_bill(
        final_bill, number_of_people
    )

    print("\n" + "=" * 40)
    print("           BILL SUMMARY")
    print("=" * 40)

    print(f"Original Bill : Rs. {bill_amount:.2f}")
    print(f"Tip Percentage: {tip_percentage}%")
    print(f"Tip Amount    : Rs. {tip_amount:.2f}")
    print("-" * 40)
    print(f"Final Bill    : Rs. {final_bill:.2f}")

    print("\nPER-PERSON BREAKDOWN")
    print("-" * 40)

    for i, share in enumerate(individual_shares, start=1):
        print(f"Person {i}: Rs. {share:.2f}")

    print("-" * 40)
    print("Thank you for using the calculator!")


if __name__ == "__main__":
    main()
