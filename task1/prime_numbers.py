num = int (input("Enter a number:"))

is_prime = True

i = 2

while i < num:

    if num % i == 0:

        is_prime = False

        break

    i +=1

result = "prime number" if is_prime == True else "not prime"

print(result)