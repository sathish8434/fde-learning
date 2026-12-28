age = 20
if age >= 18:
    print("You can vote")

    age = int(input("Age? "))
if age >= 18:
    print("Adult")
else:
    print("Child")
    marks = int(input("Marks? "))
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")

if age >= 18 and age <= 60:
    print("Working age")
    
from datetime import date

day = date.today().strftime("%a")   # gives "Mon", "Tue", ... "Sun"
print(day)
print(type(day))                     # <class 'str'>

if day == "Sat" or day == "Sun":
    print("Weekend")
else:
    print("Weekday")