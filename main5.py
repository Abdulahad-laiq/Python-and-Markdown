                     # Polymorphism with Dunder function

class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def showNumber(self):
        print(f"{self.real}i + {self.img}j")


    def __add__(self, num2):
        real22 = self.real + num2.real
        img22 = self.img + num2.img
        return Complex(real22, img22)      

    def __sub__(self, num2):
        real = self.real - num2.real
        img = self.img - num2.img
        return Complex(real, img)      

num1 = Complex(2,3)    
num1.showNumber()

num2 = Complex(5,6)
num2.showNumber()

sum = num1 + num2
sum.showNumber()

# sum = num1 - num2
# sum.showNumber()