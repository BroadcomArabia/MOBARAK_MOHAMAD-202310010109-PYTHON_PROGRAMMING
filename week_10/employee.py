# Module to collect employee information

def get_employee_info():
    print("===== Employee Information =====")
    name = input("Employee Name : ")
    emp_id = input("Employee ID : ")
    
    # Using try/except to handle errors if the user enters non-numeric values
    try:
        basic_salary = float(input("Basic Salary (RM): "))
        allowance = float(input("Allowance (RM): "))
        years_worked = int(input("Years of Service: "))
        overtime_hours = float(input("Overtime Hours: "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return None

    # Return the data as a dictionary
    return {
        "name": name,
        "id": emp_id,
        "basic": basic_salary,
        "allowance": allowance,
        "years": years_worked,
        "overtime_hours": overtime_hours
    }