from random import randint

target = randint(1,10)

count = 0

while True:

    number= int (input("enter number:"))

    count+=1


    if number == target:

        print(count,"times")  
       
        print("congrats")

        break



