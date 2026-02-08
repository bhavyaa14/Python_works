# create a fn max odd_number with one param (num)
# that will return largest odd number from num

# max_odd_number(4732)#7,3,73,473,47



def max_odd_number(num):

   while (num != 0) :
      
      digit = num % 10

      if digit % 2 != 0:
         
         print(num)

         break
      
      num = num // 10

max_odd_number(4732)