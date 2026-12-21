def slope(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    dx = x2 - x1
    dy = y2 - y1

    if dx == 0:
        return None
    return dy / dx


# Example usage
print(slope((1, 2), (4, 8)))  
print(slope((3, 1), (3, 5)))  