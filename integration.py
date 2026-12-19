def check(x, y):
    if len(x) != len(y):
        raise ValueError("x and y must have the same length")
    if len(x) < 2:
        raise ValueError("need at least 2 points")
    for i in range(1, len(x)):
        if x[i] <= x[i - 1]:
            raise ValueError("x must be strictly increasing")


def trapz(x, y):
    check(x, y)
    total = 0.0
    for i in range(1, len(x)):
        h = x[i] - x[i - 1]
        total += h * (y[i] + y[i - 1]) / 2
    return total


def simpson(x, y):
    check(x, y)
    n = len(x) - 1
    if n % 2 != 0:
        raise ValueError("Simpson needs an even number of intervals")
    h = (x[-1] - x[0]) / n
    for i in range(1, len(x)):
        if abs((x[i] - x[i - 1]) - h) > 1e-9:
            raise ValueError("Simpson needs equally spaced points")
    total = y[0] + y[-1]
    for i in range(1, n):
        if i % 2 == 1:
            total += 4 * y[i]
        else:
            total += 2 * y[i]
    return h / 3 * total
