
# Cognifyz Internship - Task 4
# Temperature Converter

while True:

    print("\n===== TEMPERATURE CONVERTER =====")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    print("4. Kelvin to Celsius")
    print("5. Fahrenheit to Kelvin")
    print("6. Kelvin to Fahrenheit")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == "7":
        print("Thank you for using Temperature Converter!")
        break

    if choice not in ["1", "2", "3", "4", "5", "6"]:
        print("Invalid choice! Please select 1 to 7.")
        continue

    try:
        temperature = float(input("Enter temperature: "))

        if choice in ["3", "4", "5", "6"] and (
            (choice in ["3", "5"] and temperature < -273.15) or
            (choice in ["4", "6"] and temperature < 0)
        ):
            print("Invalid temperature! Below absolute zero.")
            continue

        if choice == "1":
            result = (temperature * 9/5) + 32
            print("Temperature in Fahrenheit:", round(result, 2))

        elif choice == "2":
            result = (temperature - 32) * 5/9
            print("Temperature in Celsius:", round(result, 2))

        elif choice == "3":
            result = temperature + 273.15
            print("Temperature in Kelvin:", round(result, 2))

        elif choice == "4":
            result = temperature - 273.15
            print("Temperature in Celsius:", round(result, 2))

        elif choice == "5":
            result = (temperature - 32) * 5/9 + 273.15
            print("Temperature in Kelvin:", round(result, 2))

        elif choice == "6":
            result = (temperature - 273.15) * 9/5 + 32
            print("Temperature in Fahrenheit:", round(result, 2))

    except ValueError:
        print("Invalid input! Please enter a numeric temperature.")
