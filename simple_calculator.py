# simple_calculator.py - Client 05

def show_menu():
    print("\n::: RUNNING :::")
    print("Standard Calculator Menu UI:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Close Program")

def run_calculator():
    while True:
        show_menu()
        user_choice = input("Select an operation index number (1-5): ").strip()
        
        if user_choice == '5':
            print("Shutting down calculator. Goodbye!")
            break
            
        if user_choice not in ['1', '2', '3', '4']:
            print("Invalid input path choice. Please pick from 1 to 5.")
            continue
            
        try:
            first_num = float(input("Enter your first number factor: "))
            second_num = float(input("Enter your second number factor: "))
            
            if user_choice == '1':
                total = first_num + second_num
                print(f"Result: {first_num} + {second_num} = {total}")
            elif user_choice == '2':
                total = first_num - second_num
                print(f"Result: {first_num} - {second_num} = {total}")
            elif user_choice == '3':
                total = first_num * second_num
                print(f"Result: {first_num} * {second_num} = {total}")
            elif user_choice == '4':
                if second_num == 0:
                    print("Math Error: Division by zero is not allowed!")
                else:
                    total = first_num / second_num
                    print(f"Result: {first_num} / {second_num} = {total}")
                    
        except ValueError:
            print("Value Error: Please enter numerical characters only.")

if __name__ == '__main__':
    run_calculator()
