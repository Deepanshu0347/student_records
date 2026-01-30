import json

# 1. Store student details using dictionary
students = {
    "101": {
        "name": "Deepanshu Prajapati",
        "age": 21,
        "course": "B.Tech CSE",
        "marks": 85
    },
    "102": {
        "name": "Amit Sharma",
        "age": 22,
        "course": "B.Tech CSE",
        "marks": 78
    }
}

# 2. Access keys and values
print("Student Records:")
for roll_no, details in students.items():
    print(f"Roll No: {roll_no}")
    for key, value in details.items():
        print(f"  {key}: {value}")

# 3. Update an entry
students["101"]["marks"] = 90

# 4. Delete an entry
del students["102"]

# 5. Convert dictionary to JSON and save to file
with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

print("\nData saved to students.json")

# 6. Read JSON back into Python
with open("students.json", "r") as file:
    loaded_data = json.load(file)

# 7. Print clean formatted output
print("\nLoaded Data from JSON:")
for roll_no, details in loaded_data.items():
    print(f"Roll No: {roll_no}")
    for key, value in details.items():
        print(f"  {key}: {value}")
