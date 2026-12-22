"""Task 8: Define is_even(n) returning True or False."""


def is_even(n: int) -> bool:
    """Return True if n is even, otherwise False."""
    return n % 2 == 0


def main() -> None:
    n = int(input("Enter an integer: "))
    print(is_even(n))


if __name__ == "__main__":
    main()
