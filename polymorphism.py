# Q9: Polymorphism with Circle and Rectangle classes + Data Hiding

import math

class Circle:
    def _init_(self, radius):
        """Initialize circle with private radius variable"""
        self.__radius = radius  # Private variable (data hiding)
    
    def get_radius(self):
        """Getter for radius"""
        return self.__radius
    
    def set_radius(self, radius):
        """Setter for radius with validation"""
        if radius > 0:
            self.__radius = radius
        else:
            print("Error: Radius must be positive!")
    
    def area(self):
        """Calculate area of circle"""
        return math.pi * self.__radius ** 2
    
    def perimeter(self):
        """Calculate perimeter of circle"""
        return 2 * math.pi * self.__radius
    
    def display_info(self):
        """Display circle information"""
        print(f"Shape: Circle")
        print(f"Radius: {self.__radius}")
        print(f"Area: {self.area():.2f}")
        print(f"Perimeter: {self.perimeter():.2f}")


class Rectangle:
    def _init_(self, length, width):
        """Initialize rectangle with private variables"""
        self.__length = length  # Private variable (data hiding)
        self.__width = width    # Private variable (data hiding)
    
    def get_length(self):
        """Getter for length"""
        return self.__length
    
    def get_width(self):
        """Getter for width"""
        return self.__width
    
    def set_length(self, length):
        """Setter for length with validation"""
        if length > 0:
            self.__length = length
        else:
            print("Error: Length must be positive!")
    
    def set_width(self, width):
        """Setter for width with validation"""
        if width > 0:
            self.__width = width
        else:
            print("Error: Width must be positive!")
    
    def area(self):
        """Calculate area of rectangle"""
        return self._length * self._width
    
    def perimeter(self):
        """Calculate perimeter of rectangle"""
        return 2 * (self._length + self._width)
    
    def display_info(self):
        """Display rectangle information"""
        print(f"Shape: Rectangle")
        print(f"Length: {self._length}, Width: {self._width}")
        print(f"Area: {self.area():.2f}")
        print(f"Perimeter: {self.perimeter():.2f}")


# Polymorphic function that works with different shape objects
def print_shape_details(shape):
    """
    Polymorphic function that behaves differently for Circle and Rectangle
    This demonstrates runtime polymorphism
    """
    print("\n" + "="*50)
    shape.display_info()
    print("="*50)


def calculate_total_area(shapes):
    """Calculate total area of multiple shapes (polymorphism)"""
    total = 0
    for shape in shapes:
        total += shape.area()
    return total


# Demo program
if __name__ == "__main__":
    print("POLYMORPHISM AND DATA HIDING DEMONSTRATION\n")
    
    # Create shape objects
    circle1 = Circle(5)
    circle2 = Circle(7.5)
    rectangle1 = Rectangle(10, 6)
    rectangle2 = Rectangle(8, 4)
    
    # Demonstrate polymorphism - same function, different behavior
    print("--- Polymorphic Function Demonstration ---")
    shapes = [circle1, rectangle1, circle2, rectangle2]
    
    for shape in shapes:
        print_shape_details(shape)
    
    # Calculate total area (polymorphism in action)
    total_area = calculate_total_area(shapes)
    print(f"\nTotal area of all shapes: {total_area:.2f}")
    
    # Demonstrate data hiding
    print("\n\n--- Data Hiding Demonstration ---")
    print("Attempting to access private variables directly:")
    
    try:
        # This will fail - private variables cannot be accessed directly
        print(circle1.__radius)
    except AttributeError:
        print("Error: Cannot access __radius directly (private variable)")
    
    # Correct way to access private variables
    print(f"\nUsing getter method: circle1.get_radius() = {circle1.get_radius()}")
    
    # Using setter method
    print("\nUsing setter to change radius from 5 to 8:")
    circle1.set_radius(8)
    print(f"New radius: {circle1.get_radius()}")
    print(f"New area: {circle1.area():.2f}")
    
    # Validation in setter
    print("\nTrying to set invalid radius (-5):")
    circle1.set_radius(-5)
    print(f"Radius remains: {circle1.get_radius()}")