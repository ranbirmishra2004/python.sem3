"""
Q18: Multithreaded program with shared counter using Lock to prevent race conditions
"""

import threading
import time
import random

class SharedCounter:
    def _init_(self):
        self.counter = 0
        self.lock = threading.Lock()
    
    def increment_with_lock(self, thread_name, iterations):
        """Increment counter with lock (thread-safe)"""
        for i in range(iterations):
            with self.lock:  # Acquire lock
                temp = self.counter
                time.sleep(0.0001)  # Simulate some processing
                self.counter = temp + 1
                if (i + 1) % 100 == 0:
                    print(f"{thread_name}: Completed {i + 1} iterations, Counter = {self.counter}")
    
    def increment_without_lock(self, thread_name, iterations):
        """Increment counter without lock (NOT thread-safe - for demonstration)"""
        for i in range(iterations):
            temp = self.counter
            time.sleep(0.0001)  # Simulate some processing
            self.counter = temp + 1
            if (i + 1) % 100 == 0:
                print(f"{thread_name}: Completed {i + 1} iterations, Counter = {self.counter}")


def demonstrate_with_lock():
    """Demonstrate thread-safe counter increment with lock"""
    print("\n" + "=" * 70)
    print("DEMONSTRATION WITH LOCK (Thread-Safe)")
    print("=" * 70)
    
    counter = SharedCounter()
    iterations_per_thread = 500
    num_threads = 5
    
    threads = []
    
    print(f"\nStarting {num_threads} threads, each incrementing counter {iterations_per_thread} times...")
    print(f"Expected final count: {num_threads * iterations_per_thread}\n")
    
    start_time = time.time()
    
    # Create and start threads
    for i in range(num_threads):
        thread = threading.Thread(
            target=counter.increment_with_lock,
            args=(f"Thread-{i+1}", iterations_per_thread)
        )
        threads.append(thread)
        thread.start()
    
    # Wait for all threads to complete
    for thread in threads:
        thread.join()
    
    end_time = time.time()
    
    print("\n" + "-" * 70)
    print(f"Final Counter Value: {counter.counter}")
    print(f"Expected Value: {num_threads * iterations_per_thread}")
    print(f"Match: {'✓ YES' if counter.counter == num_threads * iterations_per_thread else '✗ NO'}")
    print(f"Time taken: {end_time - start_time:.4f} seconds")
    print("-" * 70)


def demonstrate_without_lock():
    """Demonstrate race condition without lock"""
    print("\n" + "=" * 70)
    print("DEMONSTRATION WITHOUT LOCK (Race Condition)")
    print("=" * 70)
    
    counter = SharedCounter()
    iterations_per_thread = 500
    num_threads = 5
    
    threads = []
    
    print(f"\nStarting {num_threads} threads WITHOUT lock...")
    print(f"Expected final count: {num_threads * iterations_per_thread}\n")
    
    start_time = time.time()
    
    # Create and start threads
    for i in range(num_threads):
        thread = threading.Thread(
            target=counter.increment_without_lock,
            args=(f"Thread-{i+1}", iterations_per_thread)
        )
        threads.append(thread)
        thread.start()
    
    # Wait for all threads to complete
    for thread in threads:
        thread.join()
    
    end_time = time.time()
    
    print("\n" + "-" * 70)
    print(f"Final Counter Value: {counter.counter}")
    print(f"Expected Value: {num_threads * iterations_per_thread}")
    print(f"Match: {'✓ YES' if counter.counter == num_threads * iterations_per_thread else '✗ NO (Race Condition!)'}")
    print(f"Time taken: {end_time - start_time:.4f} seconds")
    print("-" * 70)


def interactive_demo():
    """Interactive demonstration with user-defined parameters"""
    print("\n" + "=" * 70)
    print("CUSTOM THREAD DEMONSTRATION")
    print("=" * 70)
    
    try:
        num_threads = int(input("\nEnter number of threads: "))
        iterations = int(input("Enter iterations per thread: "))
        
        if num_threads <= 0 or iterations <= 0:
            print("Please enter positive numbers!")
            return
        
        counter = SharedCounter()
        threads = []
        
        print(f"\nStarting {num_threads} threads with lock...")
        print(f"Each thread will increment counter {iterations} times")
        print(f"Expected final count: {num_threads * iterations}\n")
        
        start_time = time.time()
        
        for i in range(num_threads):
            thread = threading.Thread(
                target=counter.increment_with_lock,
                args=(f"Thread-{i+1}", iterations)
            )
            threads.append(thread)
            thread.start()
        
        for thread in threads:
            thread.join()
        
        end_time = time.time()
        
        print("\n" + "-" * 70)
        print(f"Final Counter Value: {counter.counter}")
        print(f"Expected Value: {num_threads * iterations}")
        print(f"Correct: {'✓ YES' if counter.counter == num_threads * iterations else '✗ NO'}")
        print(f"Time taken: {end_time - start_time:.4f} seconds")
        print("-" * 70)
        
    except ValueError:
        print("Invalid input! Please enter valid integers.")
    except Exception as e:
        print(f"An error occurred: {e}")


def main():
    print("=" * 70)
    print("MULTITHREADED SHARED COUNTER WITH LOCK DEMONSTRATION")
    print("=" * 70)
    
    while True:
        print("\nChoose an option:")
        print("1. Demonstrate WITH Lock (Thread-Safe)")
        print("2. Demonstrate WITHOUT Lock (Race Condition)")
        print("3. Custom Interactive Demo")
        print("4. Run All Demonstrations")
        print("5. Exit")
        
        try:
            choice = int(input("\nEnter your choice (1-5): "))
            
            if choice == 1:
                demonstrate_with_lock()
            elif choice == 2:
                demonstrate_without_lock()
            elif choice == 3:
                interactive_demo()
            elif choice == 4:
                demonstrate_with_lock()
                demonstrate_without_lock()
            elif choice == 5:
                print("\nExiting program. Goodbye!")
                break
            else:
                print("Invalid choice! Please enter a number between 1 and 5.")
        
        except ValueError:
            print("Invalid input! Please enter a number.")
        except KeyboardInterrupt:
            print("\n\nProgram interrupted by user.")
            break


if __name__ == "__main__":
    main()