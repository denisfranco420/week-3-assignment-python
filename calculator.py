# Function to calculate the final price after applying discount
def calculate_discount(price, discount_percent):
    if discount_percent >= 30:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price  # No discount applied if less than 30%

# Main program
try:
    original_price = float(input("Enter the original price: "))
    discount = float(input("Enter the discount percentage: "))

    final_price = calculate_discount(700, 30)

    if discount >= 30:
        print(f"Final price after {discount}% discount: {final_price:.2f}")
    else:
        print(f"No discount applied. Price remains: {final_price:.2f}")

except ValueError:
    print("Please enter valid numeric values for price and discount.")
