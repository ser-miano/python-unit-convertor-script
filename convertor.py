import random
from multipliers import conversion_table

def main():
    _, units = conversion_table()

    while True:
        print(f"\n{list(units.keys())}")
        user_input = input("\nCategory: ").strip().upper().replace(" ", "_")
        if user_input in ["Q", "QUIT"]:
            print("\nSESSION OVER")
            print(list(units.keys()))
            break

        matches = [cat for cat in units.keys() if cat.startswith(user_input)]
        if len(matches) == 1:
            category = matches[0]
        elif len(matches) < 1:
            print(f"Did you mean: {", ".join(matches)}?")
            continue
        else:
            print("Invalid category.")
            continue
        
        if category not in units:
            print("Invalid category.")
            continue
        for abbreviation, name in units[category].items():
            print(f" {abbreviation}: {name}")

        from_unit = input("From unit: ").strip()
        to_unit = input("To unit: ").strip()
        if category in ["DIGITAL_STORAGE", "TEMPERATURE"]:
            from_unit, to_unit = from_unit.upper(), to_unit.upper()
        else:
            from_unit, to_unit = from_unit.lower(), to_unit.lower()
        if from_unit not in units[category] or to_unit not in units[category]:
            print("Invalid unit")
            continue

        try:
            value = float(input("Value: "))
        except ValueError:
            print(f"Enter valid number eg -> {random.randint(34, 988)}")
            continue

        result = convert(value, from_unit, to_unit)
        print(f"{value:g} {from_unit} = {result:.4g} {to_unit}")

def temperature(value, from_unit, to_unit):
    temp_units = {
        "C": "Celcius",
        "F": "Fahrenheit",
        "K": "Kelvin"
    }
    if value is None or (from_unit not in temp_units) or (to_unit not in temp_units):
        return None
    if from_unit == to_unit:
        return value
    
    if from_unit == "F":
        celsius = (value - 32) * 5 / 9
    elif from_unit == "K":
        celsius = value - 273.15
    else:
        celsius = value

    if to_unit == "F":
        return (celsius * 9 / 5) + 32
    elif to_unit == "K":
        return celsius + 273.15
    else:
        return celsius

def convert(value, from_unit, to_unit):
    multipliers, units = conversion_table()
    if value is None or (not from_unit) or (not to_unit):
        return None
    if from_unit in units["TEMPERATURE"] and to_unit in units["TEMPERATURE"]:
        return temperature(value, from_unit, to_unit)
    for multiplier in multipliers.values():
        if from_unit in multiplier and to_unit in multiplier:
            return value * multiplier[from_unit] / multiplier[to_unit]

def show_conversion_units():
    _, units = conversion_table()
    for conversion_category, conversion_unit in units.items():
        print(conversion_category)
        for abbreviation, name in conversion_unit.items():
            print(f"  {abbreviation}: {name}")

if __name__ == "__main__":
    main()