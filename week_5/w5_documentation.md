# Coffee Shop Billing System

## Overview

This Python program calculates the total price of a customer's order and prints a receipt. The program is divided into two files:

* **main.py** – Handles user input and runs the program.
* **utils.py** – Contains functions for calculating the total price and printing the receipt.

---

# Program Flow

1. Ask the user to enter the customer's name.
2. Ask for the quantity of coffee.
3. Ask for the quantity of tea.
4. Ask for the quantity of sandwiches.
5. Calculate the total bill.
6. Display the receipt.

---

# Pseudocode

```
START

INPUT customer name
INPUT coffee quantity
INPUT tea quantity
INPUT sandwich quantity

CALL calculate_total(coffee, tea, sandwich)
STORE returned value in total

CALL print_receipt(name, coffee, tea, sandwich, total)

END
```

---

# Function Pseudocode

## Function: calculate_total()

```
FUNCTION calculate_total(coffee, tea, sandwich)

    total = (coffee × 8.50)
          + (tea × 6.00)
          + (sandwich × 12.00)

    RETURN total

END FUNCTION
```

---

## Function: print_receipt()

```
FUNCTION print_receipt(name, coffee, tea, sandwich, total)

    DISPLAY "===== RECEIPT ====="
    DISPLAY customer name
    DISPLAY coffee quantity
    DISPLAY tea quantity
    DISPLAY sandwich quantity
    DISPLAY total amount

END FUNCTION
```

---

# Price List

| Item     | Price (RM) |
| -------- | ---------: |
| Coffee   |       8.50 |
| Tea      |       6.00 |
| Sandwich |      12.00 |

---

# File Structure

```
week_5/
│── main.py
│── utils.py
└── README.md
```

---

# Example Output

```
Customer name: Ali
Coffee quantity: 2
Tea quantity: 1
Sandwich quantity: 3

===== RECEIPT =====
Customer: Ali
Coffee: 2
Tea: 1
Sandwich: 3
-------------------
Total: RM 59.0
===================
```