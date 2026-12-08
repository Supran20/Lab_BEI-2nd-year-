"""Task 6: Create a student dictionary and print its key-value pairs using .items()."""


def main() -> None:
    student = {
        "name": "Bardan",
        "roll": 1,
        "marks": 92.5,
    }

    for key, value in student.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
