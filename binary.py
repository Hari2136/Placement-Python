num = int(input("Enter any number: "))

binary = 0

while num > 0:
    rem = num % 2
    binary = (binary * 10) + rem
    if (num > 1):
        num = int(num / 2)
    else:
        binary = (binary * 10)
        num = int(num / 2)

print("Binary equivalent is", binary)
