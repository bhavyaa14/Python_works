# GCD | HCF of two numbers

# greatest common divisor / highest common factor

num1 = int (input("enter a number:")) #4

num2 = int (input("enter a number:")) #16

limit =min(num1,num2)

gcd = 1

for i in range (1,limit+1): #i =[1,2,3,4]

    if num1 % i == 0 and num2 % i == 0: # 4%4 ==0 and 16%4 ==0

        gcd = i #gcd 4      1,2,4    
        
print(gcd)  