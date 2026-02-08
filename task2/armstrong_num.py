num = int(input("enter number:"))

count = len(str (num))

sum = 0

for i in range(1,num+1):

    digit = num % 10

    exponent = digit ** count

    sum = sum + exponent

    num = num // 10

print(sum)