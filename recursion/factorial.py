# def factorial_iter(n):
#   res = 1
#   for i in range():
#     res *= i
#   return res

def factorial_rec(n):
  if (n == 1):
    return 1
  return n * factorial_rec(n-1)

def main():
  number = int(input("Pick a number 1 - 10: "))
  print(f"{number}! = {factorial_rec(number)}")

main()