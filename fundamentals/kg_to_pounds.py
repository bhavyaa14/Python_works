POUNDS = 2.20462

weight_in_kg = int(input("enter weight in kg"))

weight_in_pounds = weight_in_kg * POUNDS

print(weight_in_kg,"KG=",weight_in_pounds,"pounds")

# pound to kg

KILOGRAM = 0.454

weight_in_pounds = int(input("enter the weight in pounds"))

weight_in_kg = weight_in_pounds * KILOGRAM

print(weight_in_pounds,"POUNDS",weight_in_kg,"kg")

# degree-cel to fh

degree_cel = int(input("enter temp in degreecelcius"))

fh = (9/5*degree_cel)+32

print(degree_cel,"C", fh,"F")

# fh to degree_cel

fh = int(input("enter temp in fh"))

degree_cel = (fh-32)*5/9

print (fh,"F",degree_cel,"C")