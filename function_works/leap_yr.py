# write a fn is leap_year with one parameter year
# return True if year is leap year else return false



def is_leap_year(year):

    if year % 100 ==0 and year % 400 ==0 or year % 100 !=0 and year % 4 ==0:

        return True
    
    else:

        return False
    
print (is_leap_year(2004))