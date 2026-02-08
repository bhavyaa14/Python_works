num1 = int (input("enter a number:")) 

num2 = int (input("enter a number:"))

limit =min(num1,num2)

gcd = 1

i =1

while i <= limit:

    if num1 % i == 0 and num2 % i == 0: 

        gcd = i   

    i += 1 
        
print(gcd)

