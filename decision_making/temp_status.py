# read temperature in deg cel

# display

# cold =  <10 deg

# cool = >10-20

# pleasent|mild = 20-25

# warm = 25-30

# hot = 30-35

# scorchig |very hot = >35


temp =int(input("enter temp in deg cel:"))

if temp < 10:

    print("COLD")

elif temp<20:

    print("COOL")

elif temp<25:

    print("MILD")

elif temp<30:

    print("WARM")

elif temp<35:

    print("HOT")

else:
    
    print("VERYHOT")







