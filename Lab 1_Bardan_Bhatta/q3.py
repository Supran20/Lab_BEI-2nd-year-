"""Task 3: Determine the quadrant or axis of a point (x, y)."""


def locate_point(x: float, y: float) -> str:
    """Return the quadrant or axis where point (x, y) lies."""
    if x == 0 and y == 0:
        return "Origin (lies on both x-axis and y-axis)"
    if x == 0:
        return "Lies on the y-axis"
    if y == 0:
        return "Lies on the x-axis"
    if x > 0 and y > 0:
        return "Quadrant I"
    if x < 0 and y > 0:
        return "Quadrant II"
    if x < 0 and y < 0:
        return "Quadrant III"
    return "Quadrant IV"


def main() -> None:
    x = float(input("Enter x: "))
    y = float(input("Enter y: "))
    print(locate_point(x, y))


if __name__ == "__main__":
    main()
