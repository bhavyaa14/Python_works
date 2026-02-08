number = 987

while number >= 10:

    sum = 0

    temp = number 

    while number != 0:

        last_digit = number % 10

        sum += last_digit

        number = number // 10

    print(f"Sum of digits of {temp} = {sum}")  

    number = sum  
    
print(number)

