arr = [153,151,1634,1771,2332]

palindrome = []

armstrong = []

prime = []

# prime number

for num in arr:

    if num>2:
       
     is_prime = True

    for i in range (2,num):

      if num % i == 0:

        is_prime = False
      
        break
    

    if is_prime:

     prime.append(num)
    
print("prime_numbers:",prime)


# armstrong

def is_armstrong(number):

    digit_count = len(str(number))

    original = number

    sum = 0

    while(number!=0):

        digit = number % 10

        sum += digit ** digit_count

        number = number // 10
    
    return sum == original

for num in arr:

    if is_armstrong(num):
        
        armstrong.append(num)

print("armstrong_numbers:",armstrong)


