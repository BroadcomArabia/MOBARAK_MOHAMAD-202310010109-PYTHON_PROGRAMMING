# Week 10 Tutorial: Employee Salary Calculator

## Project Description
This is a simple Python-based salary calculator developed for the HR department to automate manual salary calculations. The program is designed using modular programming principles by separating code into distinct modules.

## Project Structure
The project directory contains the following files:

- `main.py`: The entry point of the application that coordinates the workflow.
- `employee.py`: Handles the collection of employee personal and work data (Name, ID, Basic Salary, Allowance, Years of Service, Overtime Hours).
- `salary.py`: Contains all the logic and formulas for calculating Gross Salary, EPF (11%), SOCSO (0.5%), and Net Salary.
- `report.py`: Responsible for displaying the final salary summary report in a formatted layout.
- `README.md`: Project documentation file.

## Features / Calculations Performed
The program performs the following operations:
1.  **Input Collection:** Collects Employee Name, ID, Basic Salary, Allowance, Years of Service, and Overtime Hours.
2.  **Gross Salary Calculation:** Calculates total gross pay including Basic Salary, Allowance, and Overtime pay (at RM25/hour).
3.  **Service Bonus:** Awards a RM500 bonus to employees who have worked for more than 3 years.
4.  **Deductions:**
    - EPF deduction at **11%**
    - SOCSO deduction at **0.5%**
5.  **Net Salary:** Calculates the final take-home pay after all deductions are applied.

## How to Run
1.  Ensure you have Python installed on your machine.
2.  Open your terminal or command prompt.
3.  Navigate to the `week_10` directory.
4.  Run the following command:
    ```bash
    python3 main.py
    ```

## Example Output
When executed, the program will produce an output similar to the example below:
