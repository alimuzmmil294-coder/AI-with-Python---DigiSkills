print("Hello, World!")


class Animal:
    def sound(self):
        print("Animal Makes some sound!")


class Cat:
    def sound(self):
        print("Cats sound is : Meow, Meow!")


class Dog:
    def sound(self):
        print("Dog's sound is : Woof, woof!")


for pet in [Dog(), Cat()]:
    pet.sound()


# cat = Cat()
# animal = Animal()
# animal.sound()
# cat.sound()
# # cat.meow()
