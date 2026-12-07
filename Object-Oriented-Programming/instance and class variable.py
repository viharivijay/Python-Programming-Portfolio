
# Instance and Class Variables

class Employee:
    company = "Tech Solutions"  # Class variable

    def __init__(self, name, salary):
        self.name = name        # Instance variable
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Company:", Employee.company)


emp1 = Employee("Arun", 30000)
emp2 = Employee("Kiran", 40000)

emp1.display()
emp2.display()
