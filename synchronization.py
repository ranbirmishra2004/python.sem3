"""
Q17: Two threads printing even and odd numbers alternately with synchronization
"""

import threading
import time

class EvenOddPrinter:
    def _init_(self, n):
        self.n = n
        self.current = 1
        self.lock = threading.Lock()
        self.condition = threading.Condition(self.lock)
        
    def print_even(self):
        """Thread function to print even numbers"""
        while self.current <= self.n:
            with self.condition:
                # Wait until it's even's turn
                while self.current % 2 != 0 and self.current <= self.n:
                    self.condition.wait()
                
                if self.current <= self.n:
                    print(f"Even Thread: {self.current}")
                    self.current += 1
                    time.sleep(0.1)  # Small delay for better visualization
                    self.condition.notify()  # Notify odd thread
    
    def print_odd(self):
        """Thread function to print odd numbers"""
        while self.current <= self.n:
            with self.condition:
                # Wait until it's odd's turn
                while self.current % 2 == 0 and self.current <= self.n:
                    self.condition.wait()
                
                if self.current <= self.n:
                    print(f"Odd Thread: {self.current}")
                    self.current += 1
                    time.sleep(0.1)  # Small delay for better visualization
                    self.condition.notify()  # Notify even thread


def main():
    print("=" * 50)
    print("Even-Odd Number Printing with Thread Synchronization")
    print("=" * 50)
    
    try:
        n = int(input("\nEnter the value of n (upper limit): "))
        
        if n <= 0:
            print("Please enter a positive number!")
            return
        
        printer = EvenOddPrinter(n)
        
        # Create threads
        odd_thread = threading.Thread(target=printer.print_odd, name="OddThread")
        even_thread = threading.Thread(target=printer.print_even, name="EvenThread")
        
        print(f"\nPrinting numbers from 1 to {n} alternately:\n")
        
        # Start threads
        odd_thread.start()
        even_thread.start()
        
        # Wait for both threads to complete
        odd_thread.join()
        even_thread.join()
        
        print("\nAll numbers printed successfully!")
        print("=" * 50)
        
    except ValueError:
        print("Invalid input! Please enter a valid integer.")
    except Exception as e:
        print(f"An error occurred: {e}")


if _name_ == "_main_":
    main()