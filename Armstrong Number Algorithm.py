#Implementation of Armstrong Number Algorithm in Python
def is_armstrong_number(num):
    """
    Check if a number is an Armstrong number.
    An Armstrong number is an n-digit number that is equal to the sum of its own digits each raised to the power of n.
    """
    # Convert the number to string to easily iterate over digits
    digits = str(num)
    n = len(digits)
    
    # Calculate the sum of each digit raised to the power of n
    armstrong_sum = sum(int(digit) ** n for digit in digits)
    
    # Check if the sum is equal to the original number
    return armstrong_sum == num 
# Example usage
print(is_armstrong_number(153))  # True
print(is_armstrong_number(9474)) # True 
print(is_armstrong_number(123))  # False