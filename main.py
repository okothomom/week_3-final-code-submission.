def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.
    
    Args:
        price (float): The original price of the item
        discount_percent (float): The discount percentage to apply
        
    Returns:
        float: The final price after discount (if applicable), otherwise the original price
    """
    # Check if discount is 20% or higher
    if discount_percent >= 20:
        # Calculate discount amount and subtract from original price
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        # If discount is less than 20%, return original price unchanged
        return price


# Main program execution
if __name__ == "__main__":
    # Prompt user to enter the original price
    try:
        original_price = float(input("Enter the original price of the item: $"))
        
        # Prompt user to enter the discount percentage
        discount_percentage = float(input("Enter the discount percentage: "))
        
        # Validate that price and discount are non-negative
        if original_price < 0 or discount_percentage < 0:
            print("Error: Price and discount percentage must be non-negative values.")
        else:
            # Calculate the final price using the calculate_discount function
            final_price = calculate_discount(original_price, discount_percentage)
            
            # Display the result to the user
            if discount_percentage >= 20:
                print(f"Discount applied! Final price: ${final_price:.2f}")
            else:
                print(f"No discount applied (discount must be 20% or higher). Original price: ${original_price:.2f}")
                
    except ValueError:
        # Handle invalid input (non-numeric values)
        print("Error: Please enter valid numeric values for price and discount percentage.")
