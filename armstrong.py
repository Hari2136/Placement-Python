num = int(input("Enter the number: "))
inum = num
pow_sum = 0

def length(num):
    l = 0
    while num > 0:
        l = l + 1
        num = int(num / 10)
    return l

lengg = length(num)

while num > 0:
    d = num % 10
    pow_sum = pow_sum + d ** lengg
    num = int(num / 10)

if pow_sum == inum:
    print("Armstrong number")
else:
    print("Not armstrong number")
