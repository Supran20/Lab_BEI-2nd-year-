"""Task 4: Print the multiplication table of a user-entered number."""


def main() -> None:
    num = int(input("Enter a number: "))

    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")


if __name__ == "__main__":
    main()
