# display PING if num is /3

# display PONG if num is /5

# display PINGPONG if num is /15



num =int(input("enter a number:"))

if num % 15 ==0:

    print ("PINGPONG")

elif num % 5 ==0:

    print("PONG")
     
elif num % 3 ==0:

    print("PING")
     
