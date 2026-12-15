
def convert_length(value, from_unit, to_unit):
    units = {
        "km": 1000,
        "m": 1,
        "cm": 0.01,
        "inch": 0.0254
    }
    return value * units[from_unit] / units[to_unit]


def convert_weight(value, from_unit, to_unit):
    units = {
        "kg": 1,
        "g": 0.001,
        "lb": 0.45359237
    }
    return value * units[from_unit] / units[to_unit]


def convert_temperature(value, from_unit, to_unit):
    if from_unit == "C":
        celsius = value
    elif from_unit == "F":
        celsius = (value - 32) * 5 / 9
    elif from_unit == "K":
        celsius = value - 273.15
    else:
        raise ValueError("Invalid temperature unit")

    if celsius < -273.15:
        raise ValueError("Below absolute zero")

    if to_unit == "C":
        return celsius
    elif to_unit == "F":
        return celsius * 9 / 5 + 32
    elif to_unit == "K":
        return celsius + 273.15
    else:
        raise ValueError("Invalid temperature unit")


def main():
    while True:
        print("\nSMART UNIT CONVERTER")
        print("1. Length")
        print("2. Weight")
        print("3. Temperature")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "4":
            print("Thank you!")
            break

        try:
            value = float(input("Enter value: "))
            from_unit = input("From unit: ").strip()
            to_unit = input("To unit: ").strip()

            if choice == "1":
                result = convert_length(value, from_unit, to_unit)
            elif choice == "2":
                result = convert_weight(value, from_unit, to_unit)
            elif choice == "3":
                result = convert_temperature(
                    value, from_unit.upper(), to_unit.upper()
                )
            else:
                print("Invalid choice")
                continue

            print("Converted result:", round(result, 4))

        except (ValueError, KeyError):
            print("Invalid input. Please check your value and units.")


if __name__ == "__main__":
    main()

