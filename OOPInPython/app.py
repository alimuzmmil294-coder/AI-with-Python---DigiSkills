"""Demonstrate polymorphism with a shared method name."""
print("Hello, World!")


class Animal:
    """Base example showing a general animal sound."""

    def sound(self):
        print("Animal Makes some sound!")


class Cat:
    """Provide the cat-specific implementation of ``sound``."""

    def sound(self):
        print("Cats sound is : Meow, Meow!")


class Dog:
    """Provide the dog-specific implementation of ``sound``."""

    def sound(self):
        print("Dog's sound is : Woof, woof!")


# Python only needs each object to provide the method being called (duck typing).
for pet in [Dog(), Cat()]:
    pet.sound()


# Uncomment these lines to compare individual objects and their behavior:
# cat = Cat()
# animal = Animal()
# animal.sound()
# cat.sound()
