numbers = [11,12,13,33,131,343,12321,1234]

for i in range(len(numbers)):

    num = numbers[i]

    original = num

    reverse = 0

    while num > 0:

        digit = num % 10

        reverse = reverse * 10 + digit

        num = num // 10

    if original == reverse:

     print(original)