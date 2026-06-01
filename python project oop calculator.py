import math

class calculator:
    def __init__(self):
        self.operations={}
        self.init()

    def init (self):
        self.operations={
            '+': lambda a, b: a + b,
            '-': lambda a, b: a - b,
            '*': lambda a, b: a * b,
            '/': lambda a, b: a / b,

        }

    def add_operation(self,symbol,func):
        self.operations[symbol]=func

    def calculate(self,num1,symbol,num2):
        #checking whether the number is a float or an interger
        if not isinstance(num1, (int, float)):
            print(f"Error: '{num1}' is not a valid number.")
            raise TypeError(f"Invalid input: '{num1}' is not a number.")
 
        if not isinstance(num2, (int, float)):
            print(f"Error: '{num2}' is not a valid number.")
            raise TypeError(f"Invalid input: '{num2}' is not a number.")
        
        #checking whether the operation is valid

        if symbol not in self.operations:
            print("Error! invalid operation")
            raise ValueError(f"Unsupported operation: '{symbol}'.")
 
        return self.operations[symbol](num1, num2)
    
    #Advanced operations
def exponentiation(base, exp):
        return math.pow(base, exp)
    
def square_root(num, _=None):
        if num < 0:
           raise ValueError("Cannot take square root of a negative number.")
        return math.sqrt(num)
                          
def logarithm(num, base=math.e):
    
        if num <= 0:
            raise ValueError("Logarithm is only defined for positive numbers.")
        if base <= 0 or base == 1:
            raise ValueError("Logarithm base must be positive and not equal to 1.")
        return math.log(num, base)
    


def get_number(prompt):
    #Prompt the user until a valid number is entered.
     while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print(f" '{raw}' is not a valid number. Please try again.")
 
 


    
def main():
    calc = calculator()
 
    # Register advanced operations
    calc.add_operation('**', exponentiation)
    calc.add_operation('sqrt', square_root)   
    calc.add_operation('log', logarithm)

    print("-" * 48)
    print("       Welcome to the Python Calculator")
    print("-" * 48)
    print("Basic ops : +  -  *  /")
    print("Advanced  : **  sqrt  log")
    print("  sqrt <num> → √num   (second number ignored)")
    print("  log <num> <base>  → log_base(num)")
    print("Type 'exit' as the operation to quit.")
    print("-" * 48)

    while True:
        print()
        num1 = get_number("Enter the first number : ")
    
        symbol = input("Enter the operation: ").strip()
        if symbol.lower() == 'exit':
            print("Goodbye!")
            break
    
        num2 = get_number("Enter the second number: ")
    
        try:
            result = calc.calculate(num1, symbol, num2)
            print(f"   Result: {num1} {symbol} {num2} = {result}")
        except ZeroDivisionError:
                print("   Error: Division by zero is undefined.")
        except (TypeError, ValueError) as e:
                print(f"   {e}")

if __name__ == "__main__":
    main()
    
            
            

