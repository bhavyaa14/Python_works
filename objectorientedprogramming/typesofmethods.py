class Employee:

    def __init__(self,id,name):
        
        self.id = id

        self.name = name

    def display_employee(self): #instance method

        print(self.id,self.name)

    @classmethod

    def cls_method_demo(cls): #class method

        print("inside class method")

    @staticmethod

    def static_method_demo(): #static method

        print("inside static method")


Employee.cls_method_demo()

Employee.static_method_demo()


