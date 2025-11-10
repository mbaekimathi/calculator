import streamlit as st
import math

# Calculator class
class Calculator:
    def __init__(self):
        self.operations = {}
        self.init()

    def init(self):
        self.operations["+"] = self.add
        self.operations["-"] = self.subtract
        self.operations["*"] = self.multiply
        self.operations["/"] = self.divide

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Error: Division by zero"
        return a / b

    def add_operation(self, symbol, func):
        self.operations[symbol] = func

    def calculate(self, num1, operation_symbol, num2):
        if operation_symbol not in self.operations:
            return "Error: Invalid operation"
        try:
            return self.operations[operation_symbol](num1, num2)
        except Exception as e:
            return f"Error: {e}"

# Advanced operations
def exponent(base, exponent):
    return base ** exponent

def square_root(number, _):
    if number < 0:
        return "Error: Negative number"
    return math.sqrt(number)

def logarithm(number, base):
    if number <= 0 or base <= 0:
        return "Error: Invalid input for log"
    return math.log(number, base)

# Streamlit App
def main():
    st.set_page_config(page_title="Smart Calculator", page_icon="🧮", layout="centered")
    st.title("🧮 Simple & Advanced Calculator")

    calc = Calculator()
    calc.add_operation("^", exponent)
    calc.add_operation("sqrt", square_root)
    calc.add_operation("log", logarithm)

    operations = ["+", "-", "*", "/", "^", "sqrt", "log"]
    st.markdown("### Select operation and enter values")

    col1, col2 = st.columns(2)
    num1 = col1.number_input("First number", value=0.0, step=1.0)
    operation = st.selectbox("Operation", operations)
    num2 = 0.0 if operation == "sqrt" else col2.number_input("Second number", value=0.0, step=1.0)

    if st.button("Calculate"):
        result = calc.calculate(num1, operation, num2)
        st.success(f"Result: {result}")

    st.markdown("---")
    st.caption("Built with ❤️ using Streamlit")

if __name__ == "__main__":
    main()
