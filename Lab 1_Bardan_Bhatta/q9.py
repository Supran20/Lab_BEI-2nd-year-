"""Task 9: Define slope(p1, p2) returning dy/dx, or None for a vertical line."""


def slope(p1: tuple[float, float], p2: tuple[float, float]) -> float | None:
    """Return the slope dy/dx between p1 and p2, or None if the line is vertical."""
    x1, y1 = p1
    x2, y2 = p2
    dx = x2 - x1
    dy = y2 - y1

    if dx == 0:
        return None
    return dy / dx


def main() -> None:
    x1 = float(input("Enter x1: "))
    y1 = float(input("Enter y1: "))
    x2 = float(input("Enter x2: "))
    y2 = float(input("Enter y2: "))

    result = slope((x1, y1), (x2, y2))
    print(f"Slope: {result}")


if __name__ == "__main__":
    main()
