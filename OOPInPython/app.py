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


# Duck typing: each object only needs to provide the method being called.
for pet in [Dog(), Cat()]:
    pet.sound()


# Uncomment these lines to call the method on individual objects:
# cat = Cat()
# animal = Animal()
# animal.sound()
# cat.sound()
