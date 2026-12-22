"""Task 2: Check age eligibility (minimum age 18)."""


def main() -> None:
    age = int(input("Enter age: "))

    if age < 0:
        print("Invalid age.")
    elif age >= 18:
        print("Eligible")
    else:
        print("Not eligible")


if __name__ == "__main__":
    main()
