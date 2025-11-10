                                # Property decorator example
class Student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math

    @property
    def percentage(self):
        total = str((self.phy + self.chem + self.math) /3) + "%"
        return total 

s1 = Student(85, 90, 95)
print(s1.percentage)

s1.phy = 70

print(s1.percentage)  # Accessing the percentage property