# create a fn odd_even_count with one parameter number 
# fn display count of odd_number and count of even_number

# odd_even_count(1234)


def odd_even_count(num):
    
    odd_count = 0


    even_count = 0

    
    while (num != 0):

        digit = num % 10

        if num % 2 != 0: 

          odd_count+=1

          print(odd_count) 

          num = num // 10

        else:
           
           print(even_count)
           
           

