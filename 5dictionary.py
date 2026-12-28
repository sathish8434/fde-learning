student = {"name": "Ravi", "age": 12, "city": "Chennai"}
print(student)

print(student["name"])    # Ravi
print(student["age"])     # 12

print(student.get("phone"))            # None (no crash)
print(student.get("phone", "No phone")) # No phone


student["phone"] = "98765"   # add a new key
student["age"] = 13          # change a value
del student["city"]          # remove a key
print(len(student))          # number of keys → 3

print(student)

for key, value in student.items():
    print(f"{key}: {value}")

if "name" in student:
    print("Name found")

