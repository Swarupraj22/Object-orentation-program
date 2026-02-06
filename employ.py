class Employee:
    def __init__(self):
        print("Employee created")
    def __del__(self):
        print("Destructer called")
    
def Create_obj():
    print("Making Object..")
    obj=Employee()
    print("Function ends")
    return obj 

print("Calling Create_obj(function..)")
obj=Create_obj()
print("Program ends")