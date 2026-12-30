class Bicycle:
    def __init__(self, brand, model, total_km=0, is_available=True):
        self.brand = brand
        self.model = model
        self.total_km = total_km
        self.is_available = is_available

    def ride(self, distance):
        if distance > 0:
            if self.is_available:
                self.total_km += distance
            else:
                raise ValueError("Bike is not available!")
        else:
            raise ValueError("Distance <= 0")

    def get_info(self):
        return f"Brand: {self.brand}, Model: {self.model}, Total distance: {self.total_km}, Available: {self.is_available}"

class Trip:
    def __init__(self, bicycle, distance):
        self.bicycle = bicycle
        self.distance = distance


    def start_trip(self):
        return self.bicycle.ride(self.distance)


bike = Bicycle("Trek", "FX2", is_available=False)
try:    
    bike.ride(1)
    trip = Trip(bike, 14)
    trip.start_trip()
    print(bike.get_info())
except ValueError as error:
    print(error)