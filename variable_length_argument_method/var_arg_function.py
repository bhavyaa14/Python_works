"""
*args (receive parameters as tuple)
**kwargs(key word argument)(receive parameter as dictionary)

"""

def display_person_details(*args):

    print(args)

    name=args[0]

    address = args[1]

    print(name)

    print(address)

display_person_details("james","street1","uk","london",7899090)





def display_student_details(**kwargs):

    print(kwargs)

display_student_details(roll = 1234,name="tom",place="london")
