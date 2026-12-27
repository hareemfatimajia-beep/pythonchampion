class pet:

    species = "mammal"

    def __init__(self, name , age , color , fav_treat ):

        self.name = name 
        self.age = age
        self.color = color
        self.fav_treat = fav_treat

c = pet("maya",4,"light orange","fish")
d = pet("kem",4,"white and brown","dog treats")

print("cat name is",c.name)
print("cat age is ",c.age)
print("cat skin color is",c.color)
print("cat favourite treat is ",c.fav_treat)

print("Dogs name is ",d.name)
print("Dogs age is",d.age)
print("Dogs skin color is",d.color)
print("Dogs favourite treat is",d.fav_treat)

print("The species is",c.species)
print("The species is",d.species)