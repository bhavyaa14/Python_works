# method_overloading

# this overloading method doesn't work on python
# bcs python is interpreted language it only store in last memory location

class Calculator:

    def add (self,num1,num2):

        print(num1+num2)

    def add (self,num1,num2,num3): 

        print(num1+num2+num3)

    def add (self,num1,num2,num3,num4):

        print(num1+num2+num3+num4)

calculator_insatance = Calculator()

calculator_insatance.add(10,20,30,40) #  only 4 parameters will work,3parameter and 2 parameter doesn't work


#args

class Operation:

    def add(self,*args):

        print(sum(args))

operation_instance = Operation()

operation_instance.add(10,20)

operation_instance.add(10,20,30)

operation_instance.add(10,20,30,40)