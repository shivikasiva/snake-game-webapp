def fibonacci_series(n):
    series = [0, 1]
    while len(series) < n:
        next_value = series[-1] + series[-2]
        series.append(next_value)
    return series[:n]

# Example usage:
if __name__ == "__main__":
    n = 10  # Change this value for a different number of terms
    fib_series = fibonacci_series(n)
    print(f"Fibonacci series with {n} terms: {fib_series}")

