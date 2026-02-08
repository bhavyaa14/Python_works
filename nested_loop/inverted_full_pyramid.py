#   *  *   *   *   *
#    *   *   *   *
#      *   *   *
#        *   *
#          *

for row in range (1,6):
     
     for space in range (row-1):
         
         print (" ", end="")

     for col in range (1,6-row+1):

        print ("* ",end="")

     print()


