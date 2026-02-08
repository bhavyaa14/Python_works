class Employee:

    def __init__(self,id,name,department):

        self.id = id

        self.name = name

        self.department = department

    @property
    def get_name(self):

        print(self.name)

employee_instance = Employee(120 ,"vijay" , "hr")

employee_instance.get_name

print(employee_instance.id)

print(employee_instance.department)

