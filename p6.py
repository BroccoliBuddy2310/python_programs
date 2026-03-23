class Employee:
    # Constructor to initialize attributes
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    # Method to display information
    def display(self):
        print(self.name, self.salary)

# Creating an object
e1 = Employee("Rahul", 30000)
e1.display()