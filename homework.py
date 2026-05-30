class Vehicle:
    def __init__(self, capacity):
        self.capacity = capacity

class Bus(Vehicle):
    def __init__(self, capacity, fare):
        super().__init__(capacity)
        self.fare = fare

    def totalfare(self):
        return self.capacity * self.fare
    
b = Bus(50,100)
print("totalfare", b.totalfare())
