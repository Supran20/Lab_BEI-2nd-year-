"""Task 7: Generate the first 10 multiples of 3 using a list comprehension."""


def main() -> None:
    multiples_of_3 = [3 * i for i in range(1, 11)]
    print(multiples_of_3)


if __name__ == "__main__":
    main()
