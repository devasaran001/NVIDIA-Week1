def even(number):
    return number % 2 == 0


def largest(a, b, c):
    return max(a, b, c)


def factorial(number):
    if number < 0:
        raise ValueError("Factorial requires a nonnegative integer.")

    result = 1
    for factor in range(1, number + 1):
        result *= factor

    return result


def multiplication(number):
    return [number * factor for factor in range(1, 11)]


def filtered_sum(limit):
    total = 0
    number = 0

    while number < limit:
        number += 1
        if not even(number):
            continue

        total += number

    return total


if __name__ == "__main__":
    assert even(4) and not even(3)
    assert largest(3, 9, 2) == 9
    assert factorial(5) == 120
    assert multiplication(2)[-1] == 20
    assert filtered_sum(6) == 12

    print("Five exercise checks passed")
