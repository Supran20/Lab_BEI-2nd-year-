"""Task 1: Compute dx and dy from two points."""


def main() -> None:
    x1 = float(input("Enter x1: "))
    y1 = float(input("Enter y1: "))
    x2 = float(input("Enter x2: "))
    y2 = float(input("Enter y2: "))

    dx = x2 - x1
    dy = y2 - y1

    print(f"dx = {dx}")
    print(f"dy = {dy}")


if __name__ == "__main__":
    main()
