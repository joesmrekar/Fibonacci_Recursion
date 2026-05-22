
# Recursive function to get Fibonacci number
def fibonacci(n):
    # Base cases
    if n == 1:
        return 0
    elif n == 2:
        return 1
    
    # Recursive case
    return fibonacci(n - 1) + fibonacci(n - 2)


def main():
    n = int(input("Enter count: "))

    if n <= 0:
        print("Please enter a positive integer.")
    else:
        print("Loop\tFibonacci")
        for i in range(1, n + 1):
            print(i, "\t", fibonacci(i))


main()
