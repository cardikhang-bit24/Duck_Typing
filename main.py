class Animal:
    alive= True
class Dog(Animal):
    def speak(self):
        print("WOOF")
class Cat(Animal):
    def speak(self):
        print("MOEW")
class Car:
    def speak(self):
        print("HONK")
    alive = False
animals = [Dog(), Cat(), Car()]
for animal in animals:
    animal.speak()
    print(animal.alive)
