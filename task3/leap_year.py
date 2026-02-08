year = [1900,1901,1991,1992,1993,1994,2000,2024,2021,2011]

for i in range(0, len(year)):

    leap_year = year[i]

    if (leap_year % 4 == 0 and leap_year % 100 != 0) or (leap_year % 400 == 0):
        
        print(leap_year)
