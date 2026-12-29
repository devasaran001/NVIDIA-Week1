def even(n):
    return n % 2 == 0
def largest(a,b,c):
    return max(a,b,c)
def factorial(n):
    if n < 0: raise ValueError("nonnegative only")
    result = 1
    for i in range(1,n+1): result *= i
    return result
def multiplication(n):
    return [n*i for i in range(1,11)]
def filtered_sum(n):
    total = 0
    i = 0
    while i < n:
        i += 1
        if i % 2: continue
        total += i
    return total
if __name__ == "__main__":
    assert even(4) and not even(3)
    assert largest(3,9,2) == 9
    assert factorial(5) == 120
    assert multiplication(2)[-1] == 20
    assert filtered_sum(6) == 12
    print("Five exercise checks passed")
