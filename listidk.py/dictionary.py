dict = {"name":"hareem","age":10,"food":"shwarma","sport":"basketball"}

#print
print(dict["name"])
print(dict["age"])
print(dict["food"])
print(dict["sport"])

# .get
print(dict.get("name"))
print(dict.get("age"))
print(dict.get("food"))
print(dict.get("sport"))

# add a new value 
dict["age"] = 9
dict["gender"] = "female"
print(dict)

# removing a value
print(dict.pop("age"))
print(dict)

# asking for the lenght
print(len(dict))

# to look up it's matching value
for i in dict:
    print(dict[i])