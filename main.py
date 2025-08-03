class Dog:
    species = "Canis Familiaris"

    def __init__(self,naam,age):
        self.name=naam
        self.age = age
    def bark(self):
        return f"{self.Name} says Woof!"
    
dog1 = Dog("Buddy",3)
dog2 = Dog("Max",3)
print(dog1.name)
print(dog2.age)
print(Dog.species)
print(dog1.species)


class Employee:
    company= "TechCorp"
    def __init__(self,name, salary):
        self.name = name
        self.salary = salary

    def display_info(self):
        print(f"Name: {self.name}, Salary: ${self.salary}, Company: {Employee.company}")

    @classmethod 
    def change_company(cls,new_company):
        cls.company = new_company

emp1 = Employee("Bablu", 60000)
emp2 = Employee("Hablu", 75000)

emp1.display_info()
Employee.change_company("DataTech")

emp1.display_info()
emp2.display_info()
