class Car:
    def get_wheel_count(self):
        return 4


class Motorcycle:
    def get_wheel_count(self):
        return 2


class Truck:
    def get_wheel_count(self):
        return 6


class VehicleFactory:
    def create_vehicle(self, vehicle_type):
        if vehicle_type == "car":
            return Car()
        elif vehicle_type == "motorcycle":
            return Motorcycle()
        elif vehicle_type == "truck":
            return Truck()
        else:
            raise ValueError(f"Unknown vehicle type: {vehicle_type}")


factory = VehicleFactory()

car = factory.create_vehicle("car")
print("Car wheel count: " + str(car.get_wheel_count()))

motorcycle = factory.create_vehicle("motorcycle")
print("Motorcycle wheel count: " + str(motorcycle.get_wheel_count()))

truck = factory.create_vehicle("truck")
print("Truck wheel count: " + str(truck.get_wheel_count()))