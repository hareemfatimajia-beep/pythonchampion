class student():
    school = "redwood internatinal school"
    def __init__(self,id,name,grade):
        self.id = id
        self.name = name
        self.grade = grade

h = student(25317,"hareem",4) 
print("school id is",h.id)
print("Name is",h.name)
print("grade is",h.grade)