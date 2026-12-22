
def main() -> None:
    student = {
        "name": "George Russell",
        "roll": 3,
        "marks": 294,
    }

    for key, value in student.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
