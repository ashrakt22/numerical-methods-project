def report_error(true_value, approx_value, tolerance):
    if true_value == 0:
        raise ValueError("true_value cannot be 0: relative error is undefined")
    if tolerance < 0:
        raise ValueError("tolerance must be non-negative")

    abs_error = abs(true_value - approx_value)
    rel_error = abs_error / abs(true_value)
    percent_error = 100 * rel_error
    accepted = percent_error <= tolerance

    return {
        "abs_error": abs_error,
        "rel_error": rel_error,
        "percent_error": percent_error,
        "accepted": accepted,
    }

if __name__ == "__main__":
    print(report_error(100, 96, 5))