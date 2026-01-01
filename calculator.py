class Calculator:
    """A simple calculator class with basic operations."""
    
    def __init__(self):
        self.history = []
        self.current_result = 0
    
    def add(self, a, b):
        """Add two numbers."""
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        self.current_result = result
        return result
    
    def subtract(self, a, b):
        """Subtract b from a."""
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        self.current_result = result
        return result
    
    def multiply(self, a, b):
        """Multiply two numbers."""
        result = a * b
        self.history.append(f"{a} × {b} = {result}")
        self.current_result = result
        return result
    
    def divide(self, a, b):
        """Divide a by b."""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        result = a / b
        self.history.append(f"{a} ÷ {b} = {result}")
        self.current_result = result
        return result
    
    def power(self, a, b):
        """Raise a to the power of b."""
        result = a ** b
        self.history.append(f"{a}^{b} = {result}")
        self.current_result = result
        return result
    
    def clear_history(self):
        """Clear calculation history."""
        self.history.clear()
    
    def get_history(self):
        """Get calculation history."""
        return self.history