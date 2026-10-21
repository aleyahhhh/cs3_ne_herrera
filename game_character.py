class GameCharacter:

    def __init__(self, health, strength, defense, speed):
        self.__health = health
        self.strength = strength
        self.defense = defense
        self.speed = speed
        self.level = 10

    def take_damage(self, hit_points):
        actual_damage = hit_points - self.defense
        self.__health -= self.__health - actual_damage
        self.defense -= actual_damage
        print(f"Player taking {hit_points} damage")
        print(f"Player has {self.defense} points")
        print(f"Actual damage: {actual_damage}")
        print(f"Remaining health: {self.__health}")

    def train(self, train_points):
        self.strength += train_points
        print(f"Player trained. Strength: {self.strength}")

    def health_regen(self, regen_points):
        self.__health += regen_points
        print(f"Player is healing: Health {self.__health}")

    def show_stat():
        print(f"Player Health: {self.__health}")
        print(f"Player Strength: {self.strength}")
        print(f"Player Defense: {self.defense}")


character_reine = GameCharacter(100, 80, 80, 50)

character_reine.__health = 50
character_reine.train(50)
character_reine.take_damage(50)
character_reine.health_regen(1)
character_reine.take_damage(10)
character_reine.health_regen(100)
character_reine.show_stat
print("-----------------------")
print(character_reine.defense)
print(character_reine.__health)
