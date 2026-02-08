from app.operations import Operations

def calculator():
    print("Welcome to the Online REPL Calculator, type 'exit' to quit")

    while True:
        user_input = input("Enter an operation (add, subtract, multiply, or divide) and two numbers, or 'exit' to quit: ")

        if user_input.lower() == "exit":
            print("Exiting Calculator...")
            break

        try:
            cur_operation, num1, num2 = user_input.split()
            num1, num2 = float(num1), float(num2)
        except ValueError:
            print("Invlaid input. Please follow the format: <operation> <num1> <num2>")
            continue

        if cur_operation == "add":
                result = Operations.addition(num1, num2)  
        elif cur_operation == "subtract":
            result = Operations.subtraction(num1, num2)  
        elif cur_operation == "multiply":
            result = Operations.multiplication(num1, num2) 
        elif cur_operation == "divide":
            try:
                result = Operations.division(num1,num2)
            except ValueError as e:
                    print(e) 
                    continue
            
        else:
            print(f"Invalid operation {cur_operation}, the available operations are add, subtract, multiply, and divide")
            continue
        
        print(f"Result: {result}")
            