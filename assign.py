#Activity one
# Base class: Superhero
class Superhero:
    def __init__(self, name, power, origin):
        self.name = name
        self.power = power
        self.origin = origin

    def introduce(self):
        print(f"I am {self.name} from {self.origin}, and I wield the power of {self.power}!")

    def use_power(self):
        print(f"{self.name} uses {self.power}! 💥")

# Subclass: FlyingHero (Inheritance + Polymorphism)
class FlyingHero(Superhero):
    def __init__(self, name, power, origin, flight_speed):
        super().__init__(name, power, origin)
        self.flight_speed = flight_speed

    def use_power(self):
        print(f"{self.name} flies at {self.flight_speed} km/h using {self.power}! 🦸‍♂️")

# Subclass: TechHero (Encapsulation with private attribute)
class TechHero(Superhero):
    def __init__(self, name, power, origin, gadgets):
        super().__init__(name, power, origin)
        self.__gadgets = gadgets  # Private attribute

    def show_gadgets(self):
        print(f"{self.name}'s gadgets: {', '.join(self.__gadgets)}")

# Example usage
hero1 = FlyingHero("Skyblade", "Wind Manipulation", "Aetheria", 500)
hero2 = TechHero("Circuit", "Technomancy", "Neo-Tokyo", ["Drone", "EMP Blaster", "Holo Shield"])

hero1.introduce()
hero1.use_power()

hero2.introduce()
hero2.use_power()
hero2.show_gadgets()


#Activity two
# Base class
class Vehicle:
    def move(self):
        print("The vehicle moves.")

# Subclasses with polymorphic behavior
class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")

# Example usage
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()