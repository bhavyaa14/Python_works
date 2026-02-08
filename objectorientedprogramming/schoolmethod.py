class Student:

    def __init__(self,rol,name,total):

        self.rol = rol

        self.name  = name

        self.total = total


    @classmethod
    def update_school_name(cls,new_school_name):

        cls.school_name = new_school_name

        print(cls.school_name)

    @staticmethod
    def is_pass(total):

        return True if total>140 else False
    
Student_instance1 = Student(1000,"hari",145)

Student_instance2 = Student(1002,"vipin",135)

Student.update_school_name("CMS")

print(Student.is_pass(Student_instance1.total))

print(Student.is_pass(Student_instance2.total))

