
                            # Inheritance and Static Methods Example

class Car:
    def __init__(self, mode):
        self.mode = mode

    @staticmethod
    def car_started():                   # Static method don't need self
        print("Car started")

    @staticmethod
    def car_stopped():
        print("Car Stopped")

class Toyota(Car):
    def __init__(self, name, model):
        self.name = name
        self.model = model
        super().car_started()
        super().__init__(mode = "Automatic")
    

car1 = Toyota("corolla", "2023") 
print(car1.name, car1.model, car1.mode)  # Accessing attributes from the parent class
car1.car_started()
car1.car_stopped()
print(car1.mode)               