class parrot:

    species = "bird"

    def __init__(self, name , age ):

        self.name = name 
        self.age = age

p = parrot("Cockatiel",4)
v = parrot("Budgerigar",4)

print("parrots name is ",p.name)
print("parrots age is ",p.age)

print("parrots name is ",v.name)
print("parrots age is ",v.age)

print("The species is",p.species)
print("The species is",v.species)