from array import array

students = ["Ali","sara","ahemed","khole","hareem"]
subjects = ("maths","English")
marks = [21,49,90,65,98]

grade = dict(zip(students,marks))
passed = set()

def gradee(mark):
    if mark > 80:
        return "A"
    elif mark > 60:
        return "B"
    elif mark < 60 :
        return "F"
for name in students:
    mark = grade[name]
    print(name , marks , grade)

    if mark > 60:
        passed.add(name)

print("Passed:",passed)
print("Highest:",max(marks))