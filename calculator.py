import tkinter as tk
from tkinter import messagebox
import math

class Calculator:
    def __init__(self, root):
        """Initialize the calculator with GUI setup and variables."""
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("300x400")
        self.root.resizable(False, False)
        
        # Variables to store calculation state
        self.current = "0"  # Current number being entered
        self.previous = ""  # Previous number for operations
        self.operator = ""  # Current operator (+, -, *, /)
        self.should_reset = False  # Flag to reset display after operation
        
        # Create the GUI
        self.create_display()
        self.create_buttons()
    
    def create_display(self):
        """Create the display area at the top of the calculator."""
        # Frame for the display
        display_frame = tk.Frame(self.root, bg='black')
        display_frame.pack(expand=True, fill='both', padx=5, pady=5)
        
        # Entry widget for displaying numbers and results
        self.display_var = tk.StringVar()
        self.display_var.set("0")
        
        self.display = tk.Entry(
            display_frame,
            textvariable=self.display_var,
            font=('Arial', 20, 'bold'),
            justify='right',
            state='readonly',  # Read-only so users can't type directly
            bg='white',
            fg='black',
            bd=0,
            highlightthickness=0
        )
        self.display.pack(expand=True, fill='both', padx=10, pady=10)
    
    def create_buttons(self):
        """Create all calculator buttons in a grid layout."""
        # Frame for buttons
        button_frame = tk.Frame(self.root)
        button_frame.pack(expand=True, fill='both', padx=5, pady=5)
        
        # Button configuration
        button_config = {
            'font': ('Arial', 14, 'bold'),
            'width': 5,
            'height': 2
        }
        
        # Define button layout (text, row, column, color, command)
        buttons = [
            # Row 0
            ('C', 0, 0, '#FF6B6B', self.clear),
            ('±', 0, 1, '#4ECDC4', self.toggle_sign),
            ('%', 0, 2, '#4ECDC4', lambda: self.handle_operator('%')),
            ('÷', 0, 3, '#45B7D1', lambda: self.handle_operator('/')),
            
            # Row 1
            ('7', 1, 0, '#96CEB4', lambda: self.handle_number('7')),
            ('8', 1, 1, '#96CEB4', lambda: self.handle_number('8')),
            ('9', 1, 2, '#96CEB4', lambda: self.handle_number('9')),
            ('×', 1, 3, '#45B7D1', lambda: self.handle_operator('*')),
            
            # Row 2
            ('4', 2, 0, '#96CEB4', lambda: self.handle_number('4')),
            ('5', 2, 1, '#96CEB4', lambda: self.handle_number('5')),
            ('6', 2, 2, '#96CEB4', lambda: self.handle_number('6')),
            ('-', 2, 3, '#45B7D1', lambda: self.handle_operator('-')),
            
            # Row 3
            ('1', 3, 0, '#96CEB4', lambda: self.handle_number('1')),
            ('2', 3, 1, '#96CEB4', lambda: self.handle_number('2')),
            ('3', 3, 2, '#96CEB4', lambda: self.handle_number('3')),
            ('+', 3, 3, '#45B7D1', lambda: self.handle_operator('+')),
            
            # Row 4
            ('0', 4, 0, '#96CEB4', lambda: self.handle_number('0')),
            ('.', 4, 1, '#96CEB4', self.handle_decimal),
            ('√', 4, 2, '#4ECDC4', self.square_root),
            ('=', 4, 3, '#FFA07A', self.calculate),
        ]
        
        # Create and place buttons
        for (text, row, col, color, command) in buttons:
            # Special handling for '0' button to span two columns
            colspan = 1
            if text == '0':
                colspan = 1  # Keep it single column for cleaner look
            
            btn = tk.Button(
                button_frame,
                text=text,
                command=command,
                bg=color,
                fg='white' if color != '#96CEB4' else 'black',
                activebackground=self.darken_color(color),
                **button_config
            )
            btn.grid(row=row, column=col, columnspan=colspan, 
                    padx=2, pady=2, sticky='nsew')
        
        # Configure grid weights for responsive resizing
        for i in range(5):  # 5 rows
            button_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):  # 4 columns
            button_frame.grid_columnconfigure(i, weight=1)
    
    def darken_color(self, color):
        """Darken a color for button press effect."""
        # Simple darkening by removing some brightness
        color_map = {
            '#FF6B6B': '#E55555',
            '#4ECDC4': '#3EB3AA',
            '#45B7D1': '#3A9BC1',
            '#96CEB4': '#82B4A0',
            '#FFA07A': '#E58A64'
        }
        return color_map.get(color, color)
    
    def handle_number(self, num):
        """Handle number button clicks."""
        if self.should_reset:
            self.current = "0"
            self.should_reset = False
        
        if self.current == "0" and num != "0":
            self.current = num
        elif self.current != "0":
            self.current += num
        
        self.update_display()
    
    def handle_decimal(self):
        """Handle decimal point button click."""
        if self.should_reset:
            self.current = "0"
            self.should_reset = False
        
        if "." not in self.current:
            self.current += "."
            self.update_display()
    
    def handle_operator(self, op):
        """Handle operator button clicks (+, -, *, /, %)."""
        if self.operator and not self.should_reset:
            # If there's a pending operation, calculate it first
            self.calculate()
        
        self.previous = self.current
        self.operator = op
        self.should_reset = True
    
    def calculate(self):
        """Perform the calculation based on stored values and operator."""
        if not self.operator or not self.previous:
            return
        
        try:
            # Convert strings to floats for calculation
            prev_num = float(self.previous)
            curr_num = float(self.current)
            
            # Perform calculation based on operator
            if self.operator == '+':
                result = prev_num + curr_num
            elif self.operator == '-':
                result = prev_num - curr_num
            elif self.operator == '*':
                result = prev_num * curr_num
            elif self.operator == '/':
                if curr_num == 0:
                    messagebox.showerror("Error", "Cannot divide by zero!")
                    self.clear()
                    return
                result = prev_num / curr_num
            elif self.operator == '%':
                result = prev_num % curr_num
            
            # Format result to remove unnecessary decimal places
            if result == int(result):
                self.current = str(int(result))
            else:
                self.current = f"{result:.10g}"  # Up to 10 significant digits
            
            # Reset state
            self.operator = ""
            self.previous = ""
            self.should_reset = True
            self.update_display()
            
        except (ValueError, OverflowError) as e:
            messagebox.showerror("Error", f"Invalid operation: {str(e)}")
            self.clear()
    
    def clear(self):
        """Clear all values and reset calculator state."""
        self.current = "0"
        self.previous = ""
        self.operator = ""
        self.should_reset = False
        self.update_display()
    
    def toggle_sign(self):
        """Toggle the sign of the current number."""
        if self.current != "0":
            if self.current.startswith("-"):
                self.current = self.current[1:]
            else:
                self.current = "-" + self.current
            self.update_display()
    
    def square_root(self):
        """Calculate square root of current number."""
        try:
            num = float(self.current)
            if num < 0:
                messagebox.showerror("Error", "Cannot calculate square root of negative number!")
                return
            
            result = math.sqrt(num)
            if result == int(result):
                self.current = str(int(result))
            else:
                self.current = f"{result:.10g}"
            
            self.should_reset = True
            self.update_display()
            
        except ValueError:
            messagebox.showerror("Error", "Invalid number for square root!")
    
    def update_display(self):
        """Update the display with the current value."""
        self.display_var.set(self.current)
    
    def bind_keyboard(self):
        """Bind keyboard events for calculator input."""
        self.root.bind('<Key>', self.handle_keypress)
        self.root.focus_set()  # Set focus to root to capture key events
    
    def handle_keypress(self, event):
        """Handle keyboard input for calculator operations."""
        key = event.char
        
        # Handle numbers
        if key.isdigit():
            self.handle_number(key)
        # Handle operators
        elif key == '+':
            self.handle_operator('+')
        elif key == '-':
            self.handle_operator('-')
        elif key == '*':
            self.handle_operator('*')
        elif key == '/':
            self.handle_operator('/')
        elif key == '%':
            self.handle_operator('%')
        # Handle special keys
        elif key == '.':
            self.handle_decimal()
        elif key == '=' or event.keysym == 'Return':
            self.calculate()
        elif event.keysym == 'Escape' or key.lower() == 'c':
            self.clear()


def main():
    """Main function to run the calculator application."""
    # Create the main window
    root = tk.Tk()
    
    # Create calculator instance
    calculator = Calculator(root)
    
    # Enable keyboard input
    calculator.bind_keyboard()
    
    # Start the GUI event loop
    root.mainloop()


if __name__ == "__main__":
    main()