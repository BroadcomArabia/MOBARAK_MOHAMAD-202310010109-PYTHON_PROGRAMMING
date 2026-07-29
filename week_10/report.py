# Module to display the salary report
# Note: We import EPF_RATE and SOCSO_RATE here to print the percentages correctly
from salary import EPF_RATE, SOCSO_RATE

def display_report(employee_data, salary_data):
    print("\n" + "="*40)
    print("          SALARY REPORT")
    print("="*40)
    print(f"Employee Name : {employee_data['name']}")
    print(f"Employee ID   : {employee_data['id']}")
    print("-" * 40)
    
    # Print financial details (formatted to 2 decimal places)
    print(f"Gross Salary  : RM {salary_data['gross_salary']:.2f}")
    
    # Add a line for the bonus if applicable (not in the screenshot, but required by activity 2.2)
    if salary_data['service_bonus'] > 0:
        print(f"Service Bonus : RM {salary_data['service_bonus']:.2f}")

    print(f"EPF ({int(EPF_RATE*100)}%)       : RM {salary_data['epf']:.2f}")
    print(f"SOCSO ({SOCSO_RATE:.1%})   : RM {salary_data['socso']:.2f}")
    print("-" * 40)
    print(f"Net Salary    : RM {salary_data['net_salary']:.2f}")
    print("="*40)