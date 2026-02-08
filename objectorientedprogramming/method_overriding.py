# method overriding

# customize behaviour in child class without changing parent class
# to provide specific implimentation of a method that is already defined in parent class



class parent:

    def home(self):

        print("parent home method")

    def vehicle(self):

        print("parent passion-pro vehicle")

class child (parent):

    def vehicle(self):

        print("child duke method")

child_instance = child()

child_instance.home()

child_instance.vehicle()


 