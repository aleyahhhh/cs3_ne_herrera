base_weight = 50,000
cargo_weight = 0

def calculate_fuel(cargo_weight):
    cargo_type = input("What type of cargo do you want to add? satellite, rover, or supplies? Type 'launch' when you're done.")
    while cargo_type():
        
        if cargo_type == "satellite":
            cargo_weight = 1,000
        elif cargo_type == "rover":
            cargo_weight = 2,500
        elif cargo_type == "supplies":
            cargo_weight = 500
        else:
            print("Error!! That item is not approved for the mission.")
        "launch" == StopIteration
        total_cargo_weight = base_weight + cargo_weight
        fuel_needed = total_cargo_weight * 3
        return total_cargo_weight and fuel_needed
    print("The total cargo weight is {total_cargo_weight} and fuel needed to launch is {fuel_needed}.")
           
print(calculate_fuel(cargo_weight))  
