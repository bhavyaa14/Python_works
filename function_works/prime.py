# create a fn is_prime with one parameter num
# return True if number is prime else return False 


def is_prime(num):

    if num<2:
       
     return False

    is_prime = True

    for i in range (2,num):

      if num % i == 0:

        is_prime = False

        break
      
      return is_prime
    
print(is_prime(7))

    


