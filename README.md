**Description:**
  This project implements a Cashier / Change Calculator System in Python using Object-Oriented Programming (OOP) principles.
  The program computes how much change should be returned to a customer and displays it in various data structures — List, Dictionary, and Static Array — to analyze efficiency and clarity of each approach.
  Each version is modular, well-commented, and demonstrates key OOP features like encapsulation, property decorators, and error handling.
  
**Objective:**
  To compare different data representation methods for solving the same real-world problem  returning change to a customer
  and evaluate which structure (list, dict, or static array) provides the most efficient and readable solution.
  
  **Version 1 — Using List:**
 - Denominations are stored in a list.
 - Each index corresponds to a denomination.
 - The program iterates through the list and appends each note/coin count.
 - Simple, beginner-friendly, and easy to visualize.
 - Output format: List of [note, count] pairs.

 **Version 2 - Using Dictionary:**
  - Denominations are stored as key-value pairs in a dictionary.
  - Keys are denominations, values are counts of notes/coins.
  - Easy to look up and update counts dynamically.
  - More structured and readable than lists.

**Version 3 - Using Static Array:**
  - Uses fixed-size arrays for both denominations and counts.
  - Demonstrates iteration using array indices.
  - More efficient but less flexible compared to lists/dicts.
  - Suitable for embedded systems or fixed-denomination scenarios.

**Conclusion:**
This project highlights how different data structures can be used to implement the same problem with varying degrees of efficiency and readability.
  - List: Simplicity
  - Dictionary: Clarity and scalability
  - Static Array: Efficiency for fixed-size data
 
