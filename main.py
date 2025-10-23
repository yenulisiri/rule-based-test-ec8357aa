class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self):
        self.result = 0.0
        print("Calculator initialized. Current result: 0.0")
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        print(f"Operation: {a} + {b} = {self.result}")
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        print(f"Operation: {a} - {b} = {self.result}")
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        print(f"Operation: {a} * {b} = {self.result}")
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            print("Error: Division by zero is not allowed.")
            return float('nan') # Not a Number to indicate an error state
        self.result = a / b
        print(f"Operation: {a} / {b} = {self.result}")
        return self.result
    def getResult(self) -> float:
        return self.result
    def clear(self) -> None:
        self.result = 0.0
        print("Calculator cleared. Result reset to 0.0")

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, uses=None):
        self.calculator = calculator
        self.uses = uses
    def __init__(self):
        self.calculator = Calculator()
        print("CalculatorUI initialized and ready.")
    def start(self) -> None:
        print("Welcome to the Console Calculator Application!")
        while True:
            self.showMenu()
            choice = input("Enter your choice (1-6): ").strip()
            if choice == '6':
                print("Exiting calculator. Goodbye!")
                break
            elif choice == '5':
                self.calculator.clear()
                print("State cleared successfully.")
            elif choice in ['1', '2', '3', '4']:
                self.performCalculation(choice)
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
            if choice != '6':
                input("Press Enter to continue...")
    def showMenu(self) -> None:
        print("\\n--- Calculator Menu ---")
        print(f"Current Result: {self.calculator.getResult():.2f}") # Display result with 2 decimal places
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Clear Result")
        print("6. Exit")
        print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value = float(input(prompt))
                return value
            except ValueError:
                print("Invalid input. Please enter a valid floating-point number.")
    def performCalculation(self, choice: str) -> None:
        num1 = self.getNumberInput("Enter first number: ")
        num2 = self.getNumberInput("Enter second number: ")
        if choice == '1':
            self.calculator.add(num1, num2)
        elif choice == '2':
            self.calculator.subtract(num1, num2)
        elif choice == '3':
            self.calculator.multiply(num1, num2)
        elif choice == '4':
            self.calculator.divide(num1, num2)
        print(f"Current result updated to: {self.calculator.getResult():.2f}")

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

