# step1: set sum as 0

# step2: last_digit

# step3: add 1ast_digit with sum

# step4: floor(remove last digit from number)

# print sum

number = 174

sum = 0

while (number !=0): #174 !=0 17 !=0 1 !=0 0 !=0
    
    digit = number % 10 # 174 %10  17 % 10 1 % 10

    sum +=digit #0+4 0+7 0+1

    number = number // 10 # 174 //10=17  17 //10=1 1//10=0

print(sum)

