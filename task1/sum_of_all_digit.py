num = int(input("Enter a number: "))

count = 0

while num > 0:

    count += num % 10
    
    num //= 10

print(count)