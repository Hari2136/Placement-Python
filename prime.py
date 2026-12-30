num = int(input("Enter any number: "))

if num == 2:
    print("Prime")

if (num < 2):
    print("Invalid")

if num % 2 == 0:
    print("Not prime")

else:
    half = int(num / 2)
    for i in range(2, half):
        if (num % i == 0):
            print("Not prime")
    else:
        print("Prime")
