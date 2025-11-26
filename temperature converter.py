def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def celsius_to_kelvin(c):
    return c + 273.15

def kelvin_to_celsius(k):
    return k - 273.15

def fahrenheit_to_kelvin(f):
    return (f - 32) * 5/9 + 273.15

def kelvin_to_fahrenheit(k):
    return (k - 273.15) * 9/5 + 32


def show_menu():
    print("\n--- TEMPERATURE CONVERTER ---")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    print("4. Kelvin to Celsius")
    print("5. Fahrenheit to Kelvin")
    print("6. Kelvin to Fahrenheit")
    print("7. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-7): ")

        if choice == "7":
            print("Thank you for using the converter. Goodbye! 👋")
            break

        try:
            value = float(input("Enter temperature value: "))
        except ValueError:
            print("❌ Invalid input. Please enter a number.")
            continue

        if choice == "1":
            print(f"{value}°C = {celsius_to_fahrenheit(value):.2f}°F")
        elif choice == "2":
            print(f"{value}°F = {fahrenheit_to_celsius(value):.2f}°C")
        elif choice == "3":
            print(f"{value}°C = {celsius_to_kelvin(value):.2f} K")
        elif choice == "4":
            print(f"{value} K = {kelvin_to_celsius(value):.2f}°C")
        elif choice == "5":
            print(f"{value}°F = {fahrenheit_to_kelvin(value):.2f} K")
        elif choice == "6":
            print(f"{value} K = {kelvin_to_fahrenheit(value):.2f}°F")
        else:
            print("❌ Invalid option. Please choose 1-7.")

# Start the app
main()
