                  # Practice - 2

class Employee:
    def __init__(self, role, dept, salary):
        self.role = role
        self.dept = dept
        self.salary = salary

    def showdetails(self):
        print("role = ", self.role)
        print("dept = ", self.dept)
        print("salary = ", self.salary)

class Engineer(Employee):
    def __init__(self, name, age):
        self.name = name
        self.age = age
        super().__init__("Engineer", "IT", "75000")        

e1 = Employee("Accountant", "Finance", "50000")
e1.showdetails() 

e2 = Engineer("Abdul Ahad", 35)
e2.showdetails()  # This will work because Engineer inherits from Employee and has a showdetails method
print(f"name = {e2.name}, Age = {e2.age}") # This will raise an error because Engineer does not have a showdetails method
