count = 0

def increment():
    global count
    count += 1

print("Before:", count)
increment()
increment()
print("After :", count)