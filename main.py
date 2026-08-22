class Employee:
    def __init__(self):
        print("Employee hired")
    def __del__(self):
        print("Employee fired")
def obj():
    print("Creating an object")
    Object=Employee()
    print("Function is ending...")
    return Object
print("Calling object function")
o=obj()
print("Program ending...")
