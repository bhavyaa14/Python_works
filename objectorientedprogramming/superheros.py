class superheros:

    name : str

    super_power : str

    universe : str

    def set_super_hero(self,name,super_power,universe):

        self.name = name

        self.super_power = super_power

        self.universe = universe

    def display_super_heros(self):

        print(self.name,self.super_power,self.universe)

batman_instance = superheros()

batman_instance.set_super_hero("BATMAN","fly,run,rich","dc")

batman_instance.display_super_heros()

minnalmurali_instance = superheros()

minnalmurali_instance.set_super_hero("minnalmurali","run","basiluniverse")

minnalmurali_instance.display_super_heros()