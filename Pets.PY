class Pet:
    print("I am a pet profile")
pet_object = Pet()
class Petprofile:
    category = "pet"
    def __init__(self, name, age, species):
        self.name = name
        self.age = age
        self.species = species
Pet1 = Petprofile("Belly", 13, "Dog")
Pet2 = Petprofile("Melly", 12, "Cat")
print("Belly is a {}".format(Pet1.category))
print("Melly is a {}".format(Pet2.category))
print("{} is {} years old and is a {}".format(Pet1.name, Pet1.age, Pet1.species))
print("{} is {} years old and is a {}".format(Pet2.name, Pet2.age, Pet2.species))