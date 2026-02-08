numbers = [151,152,153,1634,8891,345,678]

def is_armstrong(number):

    digit_count = len(str(number))

    original = number

    sum = 0

    while(number!=0):

        digit = number % 10

        exponent = digit ** digit_count

        sum += exponent

        number = number // 10

        return number
    
    print("armstong number" if original == sum else "not armstrong")
    
for num in numbers:

    if is_armstrong(num):

        print(num)