# Base class
class Smartphone:
    def __init__(self, brand, model, battery_life):
        self.brand = brand
        self.model = model
        self.battery_life = battery_life  # in hours

    def call(self, number):
        return f"{self.brand} {self.model} is calling {number}..."

    def charge(self, hours):
        self.battery_life += hours
        return f"{self.brand} {self.model} charged. Battery life: {self.battery_life} hrs"


# Child class with inheritance
class GamingPhone(Smartphone):
    def __init__(self, brand, model, battery_life, cooling_system):
        super().__init__(brand, model, battery_life)  # Call parent constructor
        self.cooling_system = cooling_system  # Extra attribute for gaming phones

    def play_game(self, game):
        return f"{self.brand} {self.model} is playing {game} 🎮 with {self.cooling_system} cooling!"

    # Example of encapsulation: private method
    def __optimize_performance(self):
        return "Performance optimized for gaming!"

    def start_game_mode(self, game):
        return f"{self.play_game(game)} | {self.__optimize_performance()}"
    

# Example usage
phone1 = Smartphone("Samsung", "S24", 20)
gaming_phone = GamingPhone("Asus", "ROG Phone 7", 15, "Liquid Cooling")

print(phone1.call("123-456-789"))
print(gaming_phone.start_game_mode("PUBG"))

#ans 2
class Vehicle:
    def move(self):
        return "This vehicle moves in some way."


class Car(Vehicle):
    def move(self):
        return "Driving 🚗"


class Plane(Vehicle):
    def move(self):
        return "Flying ✈️"


class Boat(Vehicle):
    def move(self):
        return "Sailing ⛵"


# Polymorphism in action
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    print(v.move())
