class Animal:
    def sound(self):
        return "animal Makes SOund"


class Dog(Animal):
    def sound(self):
        return "dog Barks"

class cat (Animal):
     def sound(self):
        return "cat meows"

animals= [Dog(), cat(), Animal()]


for animal in animals:
    print(animal.sound())