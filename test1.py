class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

person1 = Person("Bojidar", 22)
print(person1.name)
person1.name = "Ivan"
print(f"{person1.name} {person1.age}")

class animal:
    def __init__(self, name, age, owner_name):
        self.name = name
        self.age = age
        self.owner_name = owner_name
    def animal_info(self):
        print(f"Name: {self.name} \nAge: {self.age} \nOwner name: {self.owner_name}")
animal1 = animal("galena", 2, "Petur")

animal1.animal_info()