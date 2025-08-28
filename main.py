# ==========================================
# Assignment: Classes, Inheritance, and Polymorphism
# ==========================================

# -----------------------------
# Activity 1: Design Your Own Class 🏗️
# Example: Smartphone
# -----------------------------
class Smartphone:
    def __init__(self, brand, model, battery_life):
        self.brand = brand
        self.model = model
        self.battery_life = battery_life  # in hours

    def call(self, number):
        print(f"📞 Calling {number} from {self.model}...")

    def charge(self, hours):
        self.battery_life += hours
        print(f"🔋 {self.model} charged for {hours} hours. Battery life: {self.battery_life}h")

    def info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Battery life: {self.battery_life}h")


# Inheritance example: Smartphone subclass
class GamingPhone(Smartphone):
    def __init__(self, brand, model, battery_life, gpu_power):
        super().__init__(brand, model, battery_life)
        self.gpu_power = gpu_power  # in GFLOPS

    def play_game(self, game_name):
        print(f"🎮 Playing {game_name} on {self.model} with GPU power {self.gpu_power} GFLOPS")

    # Method overriding example
    def info(self):
        super().info()
        print(f"GPU Power: {self.gpu_power} GFLOPS")


# --- Test Activity 1 ---
print("=== Activity 1: Smartphone Example ===")
phone1 = Smartphone("Apple", "iPhone 15", 20)
phone1.call("123-456-7890")
phone1.charge(5)
phone1.info()

gaming_phone = GamingPhone("Asus", "ROG Phone 7", 15, 500)
gaming_phone.play_game("Call of Duty")
gaming_phone.info()

print("\n")

# -----------------------------
# Activity 2: Polymorphism Challenge 🎭
# -----------------------------
class Vehicle:
    def move(self):
        pass  # Placeholder for polymorphism

class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road")

class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky")

class Boat(Vehicle):
    def move(self):
        print("🛥️ Sailing on water")

# --- Test Activity 2 ---
print("=== Activity 2: Polymorphism Example ===")
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
