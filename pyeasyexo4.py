# Global variables (accessible everywhere)
account_balance = 1000.0
transaction_history = []

def display_balance():
    """
    Function with no parameters, accesses global variable
    """
    global account_balance
    print(f"Current balance: ${account_balance:.2f}")
    return account_balance

def deposit(amount):
    """
    Function with parameter, modifies global state
    """
    global account_balance, transaction_history
    
    if amount <= 0:
        print("Deposit amount must be positive!")
        return False
    
    account_balance += amount
    transaction_history.append(f"DEPOSIT: +${amount:.2f}")
    print(f"Deposited ${amount:.2f}. New balance: ${account_balance:.2f}")
    return True

def withdraw(amount, allow_overdraft=False):
    """
    Function with required and optional parameters
    """
    global account_balance, transaction_history
    
    if amount <= 0:
        print("Withdrawal amount must be positive!")
        return False
    
    if amount > account_balance and not allow_overdraft:
        print(f"Insufficient funds! Balance: ${account_balance:.2f}, Requested: ${amount:.2f}")
        return False
    
    account_balance -= amount
    transaction_history.append(f"WITHDRAWAL: -${amount:.2f}")
    print(f"Withdrew ${amount:.2f}. New balance: ${account_balance:.2f}")
    return True

def calculate_interest(principal, rate, time, compound_frequency=1):
    """
    Function with multiple parameters and default values
    Demonstrates local variables and calculations
    """
    # Local variables - only exist inside this function
    compound_amount = principal * (1 + rate/compound_frequency) ** (compound_frequency * time)
    interest_earned = compound_amount - principal
    
    # Return multiple values as tuple
    return compound_amount, interest_earned

def get_transaction_summary(num_recent=5):
    """
    Function that returns different types based on input
    """
    global transaction_history
    
    if not transaction_history:
        return "No transactions found."
    
    if num_recent == -1:  # Return all transactions
        return transaction_history.copy()
    
    # Return recent transactions
    recent = transaction_history[-num_recent:] if len(transaction_history) >= num_recent else transaction_history
    return recent

def budget_analyzer(*expenses, **categories):
    """
    Function with *args and **kwargs
    *expenses: variable number of expense amounts
    **categories: named expense categories
    """
    print("=== Budget Analysis ===")
    
    # Process positional arguments (expenses)
    total_unnamed_expenses = sum(expenses)
    print(f"Unnamed expenses: {len(expenses)} items totaling ${total_unnamed_expenses:.2f}")
    
    if expenses:
        print("Individual amounts:", [f"${exp:.2f}" for exp in expenses])
    
    # Process keyword arguments (categories)
    total_categorized = sum(categories.values())
    print(f"Categorized expenses: ${total_categorized:.2f}")
    
    if categories:
        print("By category:")
        for category, amount in categories.items():
            percentage = (amount / total_categorized) * 100 if total_categorized > 0 else 0
            print(f"  {category.title()}: ${amount:.2f} ({percentage:.1f}%)")
    
    grand_total = total_unnamed_expenses + total_categorized
    print(f"Total expenses: ${grand_total:.2f}")
    
    return grand_total

def nested_function_example():
    """
    Demonstrates nested functions and closures
    """
    base_fee = 5.0  # Local variable in outer function
    
    def calculate_transaction_fee(amount):
        """
        Nested function - has access to outer function's variables
        """
        if amount < 100:
            return base_fee
        elif amount < 500:
            return base_fee + (amount * 0.01)
        else:
            return base_fee + (amount * 0.005)
    
    def process_transaction(transaction_type, amount):
        """
        Another nested function
        """
        fee = calculate_transaction_fee(amount)
        net_amount = amount - fee if transaction_type == "withdrawal" else amount
        
        return {
            'type': transaction_type,
            'gross_amount': amount,
            'fee': fee,
            'net_amount': net_amount
        }
    
    # Return the nested function (closure)
    return process_transaction

def recursive_function_example(n):
    """
    Demonstrates recursion - function calling itself
    """
    # Base case - stops the recursion
    if n <= 1:
        return 1
    
    # Recursive case - function calls itself
    return n * recursive_function_example(n - 1)

def scope_demonstration():
    """
    Demonstrates different types of variable scope
    """
    # Local variable
    local_var = "I'm local to this function"
    
    def inner_function():
        # This function has its own local scope
        inner_local = "I'm local to the inner function"
        
        # Can access outer function's local variables
        print(f"Inner function can see: {local_var}")
        print(f"Inner function's own variable: {inner_local}")
        
        # Can access global variables
        global account_balance
        print(f"Inner function can see global balance: ${account_balance:.2f}")
    
    print(f"Outer function variable: {local_var}")
    inner_function()
    
    # This would cause an error - inner_local doesn't exist here
    # print(inner_local)  # NameError!

# Demonstrate all function concepts
def main():
    """
    Main function to demonstrate all concepts
    """
    print("=== Personal Finance Manager ===\n")
    
    # Basic function calls
    display_balance()
    deposit(200)
    withdraw(50)
    withdraw(2000)  # Should fail
    withdraw(100, allow_overdraft=True)  # Should succeed
    
    print("\n=== Interest Calculator ===")
    final_amount, interest = calculate_interest(1000, 0.05, 2, 4)
    print(f"$1000 at 5% for 2 years (quarterly compounding):")
    print(f"Final amount: ${final_amount:.2f}")
    print(f"Interest earned: ${interest:.2f}")
    
    print("\n=== Transaction History ===")
    recent_transactions = get_transaction_summary(3)
    for transaction in recent_transactions:
        print(f"  {transaction}")
    
    print("\n=== Budget Analysis ===")
    # Using *args and **kwargs
    total_spent = budget_analyzer(
        25.50, 67.80, 12.30,  # Unnamed expenses
        groceries=150.00,
        utilities=85.50,
        entertainment=45.20,
        gas=60.00
    )
    
    print(f"\nRemaining balance after expenses: ${account_balance - total_spent:.2f}")
    
    print("\n=== Advanced Function Features ===")
    
    # Nested functions and closures
    transaction_processor = nested_function_example()
    transaction_result = transaction_processor("withdrawal", 250)
    print("Transaction processing result:")
    for key, value in transaction_result.items():
        print(f"  {key}: {value}")
    
    # Recursion example
    print(f"\nFactorial of 5: {recursive_function_example(5)}")
    
    # Scope demonstration
    print("\n=== Variable Scope Demo ===")
    scope_demonstration()

# Run the demonstration
if __name__ == "__main__":
    main()
