class Charactor:
    def __init__(self, name, health, level):
        self.name = name
        self.health = health
        self.level = level
class Fighter(Charactor):
    def attack(self):
        print(f"warrior attacks \nname: {self.name} \nhealth: {self.health} \nlevel: {self.level}")
class Mage(Charactor):
    def attack(self):
        print(f"warrior attacks \nname: {self.name} \nhealth: {self.health} \nlevel: {self.level}")
class Hunter(Charactor):
    def attack(self):
        print("warrior attacks")
class Druid(Charactor):
    def attack(self):
        print("warrior attacks")

hero1 = Fighter("Badang", 100, 2)
hero2 = Mage("zhask", 50, 100)
hero3 = Hunter("amoun", 100, 40)
hero1.attack()
hero2.attack()
hero3.attack()
