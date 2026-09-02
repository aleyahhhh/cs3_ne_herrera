class Starship:

    def __init__(self, base_weight, cargo_weight, final_fuel):
        self.base_weight = base_weight
        self.cargo_weight = cargo_weight
        self.final_fuel = final_fuel

    def calculate_fuel(self):
        self.final_fuel = (self.base_weight + self.cargo_weight) * 3
        return self.final_fuel

    def load_cargo(self):
        total_cargo_weight = self.base_weight(50000) + self.cargo_weight(1000)
        return total_cargo_weight


starship = Starship(50000, 1000)
starship.load_cargo()
starship.load_cargo()
starship.load_cargo()
starship.final_fuel()