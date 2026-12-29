scores = {"John": 85, "Sara": 92, "Fraol": 78}
name=input("Enter the name: ")

try:
    print("Student score:", scores[name])
except KeyError:
        print("Student not found!")
