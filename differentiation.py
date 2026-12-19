import math


def check(h):
    if h <= 0:
        raise ValueError("h must be positive")


def forward_diff(f, x, h):
    check(h)
    return (f(x + h) - f(x)) / h


def backward_diff(f, x, h):
    check(h)
    return (f(x) - f(x - h)) / h


def central_diff(f, x, h):
    check(h)
    return (f(x + h) - f(x - h)) / (2 * h)


def second_derivative(f, x, h):
    check(h)
    return (f(x + h) - 2 * f(x) + f(x - h)) / h ** 2


def h_table(f, df, d2f, x, hs=(1e-1, 1e-2, 1e-3, 1e-4, 1e-5)):
    print("h        forward    backward   central    second")
    rows = []
    for h in hs:
        row = (h,
               abs(forward_diff(f, x, h) - df(x)),
               abs(backward_diff(f, x, h) - df(x)),
               abs(central_diff(f, x, h) - df(x)),
               abs(second_derivative(f, x, h) - d2f(x)))
        print("%-8g %-10.2e %-10.2e %-10.2e %-10.2e" % row)
        rows.append(row)
    return rows


if __name__ == "__main__":
    h_table(math.sin, math.cos, lambda t: -math.sin(t), 1.0)