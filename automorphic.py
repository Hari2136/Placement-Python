num = int(input("Enter any number: "))
inum = num

def length(num):
    l = 0
    while num > 0:
        l = l + 1
        num = int(num / 10)
    return l

lengg = length(num)
squared = num ** 2

digits = squared % (10 ** lengg)
if digits == inum:
    print("Number is automorphic")
else:
    print("Number is not automorphic")
