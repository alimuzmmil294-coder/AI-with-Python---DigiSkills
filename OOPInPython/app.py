# A small polymorphism example: each class provides the same method name,
# but each object supplies its own implementation.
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


# The loop calls `sound()` on different object types through one interface.
for pet in [Dog(), Cat()]:
    pet.sound()


# Uncomment these lines to compare individual objects and their behavior:
# cat = Cat()
# animal = Animal()
# animal.sound()
# cat.sound()
