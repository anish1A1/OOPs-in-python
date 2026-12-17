class Engine:
    def __init__(self, engine_type, horse_power) -> None:
        self.__engine_type = engine_type
        self.__horse_power = horse_power
        
    def get_detail(self) ->str:
        return f"{self.__engine_type} Engine. {self.__horse_power} HP."
    
    def start(self) ->str:
        return f"{self.__engine_type} engine has started"

# class Car owns Engine (Composition)
class Car:
    def __init__(self, brand, model, engine_type, horsepower):
        self.__brand = brand
        self.__model = model
        self.__engine_type = engine_type
        self.__horsepower = horsepower

        # Composition: Engine is created inside Car Constuctor
        self.__engine = Engine(engine_type=engine_type, horse_power=horsepower)
        
    
    
    def get_car_detail(self) -> None:
        print(f"\nCar: {self.__brand} {self.__model}")
        print(f"\nEngine: {self.__engine.get_detail()}")
        
    def start_car(self):
        print(f"\nCar of {self.__brand} is starting")
        print(self.__engine.start())
        print("Car is ready to drive")
        
# Creating Car object
my_car: Car = Car("Toyota", "Fortuner", "Diesel", 204)

# Display car details
my_car.get_car_detail()

# Start the car
my_car.start_car()

# IMPORTANT: When we delete the car, engine is also destroyed!
print("\n --- Destroying the car --- ")
del my_car # Car deleted, Engine also deleted automatically!

# We cannot access engine separately - it was part of the car
# Engine has no independent existence outside the Car

print("Car and its Engine are both destroyed!")
