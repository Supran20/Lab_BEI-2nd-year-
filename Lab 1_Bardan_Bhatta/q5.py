"""Task 5: Print the sum of all numbers from 1 to n."""


def main() -> None:
    n = int(input("Enter n: "))

    if n < 1:
        print("Sum from 1 to n is 0")
        return

    total = sum(range(1, n + 1))
    print(f"Sum from 1 to {n} = {total}")


if __name__ == "__main__":
    main()
