# Main module to coordinate the workflow

import employee
import salary
import report

def main():
    # 1. Collect employee information
    emp_data = employee.get_employee_info()
    
    # Check if data entry was successful (cancel if user made a mistake)
    if emp_data is None:
        return

    # 2. Perform salary calculations
    sal_data = salary.calculate_salary(emp_data)

    # 3. Display the final report
    report.display_report(emp_data, sal_data)

if __name__ == "__main__":
    main()