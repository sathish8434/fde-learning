words = ["apple", "Banana", "cherry", "date"]

wordsupper =[w.upper() for w in words]   # ['APPLE', 'BANANA', 'CHERRY', 'DATE']

result = [w.upper() for w in words if len(w) > 4]
print(result)   # ['APPLE', 'BANANA', 'CHERRY']