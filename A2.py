from abc import ABC, abstractmethod

class Animal:
    def __init__(self, name, habitat):
        self.name = name 
        self.habitat = habitat

    def speak(self):
         pass

    def display(self):
            print(f"Name: {self.name}  Habitat: {self.habitat}")

class Dog(Animal):
    def __init__(self, name, habitat, breed):
        Animal.__init__(self,name,habitat)
        self.breed = breed
    def speak(self):
         print("Woof!")

class Cat(Animal):
    def __init__(self, name, habitat,breed):
        Animal.__init__(self,name,habitat)
        self.breed = breed
    def speak(self):
         print("Meow!")


D = Dog("Bruno","Home","Pug")
C = Cat("Bruno","Home","Russian cat")
D.speak()
C.speak()
D.display()
C.display()

            