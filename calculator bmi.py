def get_valid_input(prompt, min_value, max_value):
    """Function to get valid numeric input within a range."""
    while True:
        try:
            value = float(input(prompt))
            if value < min_value or value > max_value:
                print(f"⚠ Please enter a value between {min_value} and {max_value}.")
            else:
                return value
        except ValueError:
            print("⚠ Invalid input. Please enter a number.")

def calculate_bmi(weight, height):
    """Function to calculate BMI."""
    return weight / (height ** 2)

def categorize_bmi(bmi):
    """Function to categorize BMI."""
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"

def main():
    print("=== BMI Calculator ===")

    # Get user input with validation
    weight = get_valid_input("Enter your weight (kg): ", 20, 300)
    height = get_valid_input("Enter your height (m): ", 0.5, 2.5)

    # Calculate BMI
    bmi = calculate_bmi(weight, height)

    # Get category
    category = categorize_bmi(bmi)

    # Display result
    print(f"\nYour BMI is: {bmi:.2f}")
    print(f"Category: {category}")

if __name__ == "__main__":
    main()
