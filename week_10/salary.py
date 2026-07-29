# Module to perform salary calculations

# Define constants
EPF_RATE = 0.11
SOCSO_RATE = 0.005
OVERTIME_RATE = 25.0  # RM25/hour

def calculate_salary(employee_data):
    basic = employee_data["basic"]
    allowance = employee_data["allowance"]
    years = employee_data["years"]
    overtime_hours = employee_data["overtime_hours"]

    # 1. Calculate overtime pay
    overtime_pay = overtime_hours * OVERTIME_RATE

    # 2. Calculate gross salary (Basic + Allowance + Overtime)
    gross_salary = basic + allowance + overtime_pay

    # 3. Service bonus (If years of service is greater than 3)
    # The bonus is set to 500 RM by default. You can change this number as needed.
    service_bonus = 500.0 if years > 3 else 0.0

    # 4. Calculate deductions (Calculated on Gross Salary + Service Bonus)
    total_before_deductions = gross_salary + service_bonus
    epf_deduction = total_before_deductions * EPF_RATE
    socso_deduction = total_before_deductions * SOCSO_RATE

    # 5. Calculate net salary
    net_salary = total_before_deductions - (epf_deduction + socso_deduction)

    return {
        "gross_salary": gross_salary,
        "service_bonus": service_bonus,
        "epf": epf_deduction,
        "socso": socso_deduction,
        "net_salary": net_salary
    }