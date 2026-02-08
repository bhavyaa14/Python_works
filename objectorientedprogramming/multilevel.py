class Grandparent:

    def house(self):

        print("grandparent house")

class Parent(Grandparent):

    def car(self):

        print("parent swift car")

class Child(Parent):

    def bike(self):

        print("child triumph bike")

child_instance = Child()

child_instance.bike()

child_instance.car()

child_instance.house()

