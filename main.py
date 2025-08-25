class Entity:
    def __init__(self , health , energy):
        self.health = health
        self.energy = energy

    # methods
    def attack(self , amount):
        print("The monster has attacked!")
        print(f"{amount} damage was dealt")
        self.energy -= 20
    
    def move(self , speed):
        print("The monster has moved")
        print(f"The montser has moved with a speed of {speed}")
Entity(health = 1000 , energy = 500)
class Shark(Entity):
    def __init__(self , speed , health , energy):
        # Monster.__init__(self , health , energy)
        super().__init__(health , energy)
        self.speed = speed

    def move(self):
        print("The shark has moved")
        print(f"The Shark has moved at the speed of {self.speed}")

    def bite(self):
        print("The Shark has bitten!")

class Scorpion(Entity):
    def __init__(self, health, energy , amount):
        super().__init__(health, energy)
        self.amount = amount

    def attack(self):
        print("The SCORPION has attacked!")
        print(f"{self.amount} damage was dealt WITH POISON!")
        self.energy -= 20
scorpion = Scorpion(health=1000 , energy=500 , amount = 100)
scorpion.attack()

# shark = Shark(speed = 10 , health = 1000 , energy = 2000)
# shark.bite()
# shark.attack(200)