class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
    def sound(self):
        print("Some animal sound")

    def show_info(self):
        print("Animal's name is " + self.name)
        print("Animal's species is " + self.species)


class Lion(Animal):
    def __init__(self, name):
        super().__init__(name, "Lion")

    def sound(self):
        print("Roar")


class Elephant(Animal):
    def __init__(self, name):
        super().__init__(name, "Elephant")

    def sound(self):
        print("Toot")


class Snake(Animal):
    def __init__(self, name):
        super().__init__(name, "Snake")

    def sound(self):
        print("Hiss")


class Zoo:
    def __init__(self):
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)

    def animal_info(self):
        for animal in self.animals:
            animal.show_info()
        print(f"There are {len(self.animals)} animal in the zoo")

    def all_animal_sound(self):
        for animal in self.animals:
            animal.sound()

king = Lion("King")
tusk = Elephant("Tusk")
kaa = Snake("Kaa")
tiger = Animal("Evil", "Tiger")

zoo = Zoo()
zoo.add_animal(king)
zoo.add_animal(tusk)
zoo.add_animal(kaa)
zoo.add_animal(tiger)

zoo.animal_info()

zoo.all_animal_sound()




