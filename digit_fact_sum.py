num = int(input("Enter the number: "))

def fact_sum(num):
    s = 0
    factorial = 0
    while(num > 0):
        f = 1
        d = num % 10
        for i in range(d,1,-1):
            f = f * i
        factorial = factorial + f
        num = int(num / 10)
    return factorial

print("Sum of factorial of digits is", fact_sum(num))
