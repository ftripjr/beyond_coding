def recursive_print_n(n, i=1):
    if n == 0:
        print(1)
    
    if (i <= n):
        print(int(i))
        recursive_print_n(n, i+1)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)

n = int(input("pick a positive number: "))
recursive_print_n(n)
fact_n = factorial(n)
print(f'factorial of {n}: {fact_n}')