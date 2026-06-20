#Herb Harrington
#CIS261
#Employee Management System
#Phase 3

from datetime import datetime

print("Welcome to Employee Management System!")
#Input Functions
def get_employee_name():
    first_name = input("Enter employee first name (or type 'ESC' to exit): ").strip()
    if first_name.upper() == "ESC":
        return "ESC", ""
    last_name = input("Enter employee last name: ").strip()
    return first_name, last_name

def get_employee_id():
    employee_id = input("Enter Employee ID: ")
    return employee_id

def get_hours_worked():
    hours = float(input("Enter hours worked: "))
    return hours

def get_hourly_rate():
    rate = float(input("Enter hourly rate: "))
    return rate
        
#Calculation Functions
def calculate_gross_pay(hours, rate):
    if hours <= 40:
        gross_pay = hours * rate    
    else:
        overtime_hours = hours - 40
        overtime_pay = overtime_hours * (rate * 1.5)
        regular_pay = 40 * rate
        gross_pay = regular_pay + overtime_pay
    return gross_pay

def calculate_deductions(gross_pay):
    deductions = gross_pay * 0.25
    return deductions

def calculate_net_pay(gross_pay, deductions):
    net_pay = gross_pay - deductions
    return net_pay

def calculate_payroll_statistics(employee_records):
    if len(employee_records) == 0:
        return 0.0, 0.0, 0.0, 0.0
    gross_pays = [record['gross_pay'] for record in employee_records]
    total_gross = sum(gross_pays)
    average_gross = sum(gross_pays) / len(gross_pays)
    highest_gross = max(gross_pays)
    lowest_gross = min(gross_pays)
    return total_gross, average_gross, highest_gross, lowest_gross

#Display Functions
def display_employee_record(first_name, last_name, employee_id, hours, rate, gross_pay, deductions, net_pay):
    print("\n--- Employee Payroll Record ---")
    print(f"Name: {first_name} {last_name}")
    print(f"Employee ID: {employee_id}")
    print(f"Hours Worked: {hours:.2f}")
    print(f"Hourly Rate: ${rate:.2f}")
    print(f"Gross Pay: ${gross_pay:.2f}")
    print(f"Deductions (25%): ${deductions:.2f}")
    print(f"Net Pay: ${net_pay:.2f}")
    print("-------------------------------\n")

    record = {
        "first_name": first_name,
        "last_name": last_name,
        "employee_id": employee_id,
        "hours": hours,
        "rate": rate,
        "gross_pay": gross_pay,
        "deductions": deductions,
        "net_pay": net_pay,
        "date": datetime.now()
    }
    
def display_summary(total_employees, total_gross, total_deductions, total_net, average_gross, highest_gross, lowest_gross):
    print("\n=== Payroll Summary ===")
    print(f"Total Employees Processed: {total_employees}")
    print(f"Total Gross Pay:          ${total_gross:.2f}")
    print(f"Total Deductions:         ${total_deductions:.2f}")
    print(f"Total Net Pay:            ${total_net:.2f}")
    print(f"Average Gross Pay:        ${average_gross:.2f}")
    print(f"Highest Gross Pay:        ${highest_gross:.2f}")
    print(f"Lowest Gross Pay:         ${lowest_gross:.2f}")
    print("========================\n")

def display_all_employess(employee_records):
    print("=" * 50)
    print("All Employees Detailed Records")
    for i, record in enumerate(employee_records, 1):
        print(f"Employee Record #{i}")
        print(f"First_name:      {record['first_name']}")
        print(f"Last_name:       {record['last_name']}")
        print(f"Employee ID:     {record['employee_id']}")
        print(f"Hours Worked:    {record['hours']}")
        print(f"Hourly Rate:     {record['rate']}")
        print(f"Gross Pay:      ${record['gross_pay']:.2f}")
        print(f"Deductions:     ${record['deductions']:.2f}")
        print(f"Net Pay:        ${record['net_pay']:.2f}")
        print("=====================================")

def find_employee_by_id(employee_records, employee_id):
    employee_id = []
    for records in employee_records:
        if employee_id == [employee_id]:
            employee_id.append(records)
    return employee_id

def find_employees_by_last_name(employee_records, last_name):
    last_name = []
    for record in employee_records:
        if last_name == [last_name]:
            return last_name

def find_overtime_employees(employee_records):
    employee_records = []
    for hours in employee_records:
        if hours > 40:
            hours.append(employee_records)
    return hours
 
def find_high_earners(employee_records, minimum_gross):
    employee_records = []
    for gross_pay in employee_records:
        if employee_records [gross_pay] >= 'minimun_gross':
            gross_pay.append(employee_records)
    return gross_pay

def display_filtered_records(employee_records, filtered_description):
        print(f"{filtered_description.upper()}")
        if len(employee_records) == 0:
            print("No matching records found.")
        else:
            print(f"Found {len(employee_records)} record(s):\n")
        for record in employee_records:
            date_string = record['date'].strftime("%m/%d/%Y")
            print(f"First_name: {record['first_name']}")
            print(f"Last_name:  {record['last_name']}")
            print(f"Employee ID:{record['employee_id']}")
            print(f"Hours:      {record['hours']}")
            print(f"Rate:       {record['rate']}")
            print(f"Gross Pay:  {record['gross_pay']}, Deductions: {record['deductions']}")
            print(f"Net Pay:   ${record['net_pay']:.2f}")
            print()

def save_to_records_file(employee_records, filename):
    try:
        with open(filename, 'w') as file:
            for record in employee_records:
                date_string = record["date"].strftime("%Y-%m-%d")
                line = f"{record['first_name']}|{record['last_name']}|{record['employee_id']}|{record['hours']:.2f}|{record['rate']:.2f}|{record['gross_pay']:.2f}|{record['deductions']:.2f}|{record['net_pay']:.2f}|{date_string}\n"
                file.write(line)
        print("\n" + "=" * 50)
        print("FILE SAVE SUCCESSFUL")
        print("=" * 50)
        print(f"Saved {len(record)} record(s) to: {filename}")
        print("=" * 50)
    except Exception as e:
        print(f"\nError saving file: {e}")

def load_records_from_file(filename):
    record = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                line = line.strip()
                parts = line.split("|")

                record = {
                        'first_name': parts[0],
                        'last-name': parts[1],
                        'employee_id': parts[2],
                        'hours': parts[3],
                        'rate': parts[4],
                        'gross_pay': parts[5],
                        'deductions': parts[6],
                        'date': datetime.strptime([parts[8], "%Y-%m-%d"])
                    }
                employee_records.append(record)
        print(f"Loaded {len(record)} record(s) from {filename}")
    except FileNotFoundError:
        print(f"file doesn't exist yet.{filename}")
    except Exception as e:
        print(f"Error reading file: {e}")
    return record

#Main Function
def main():
    filename = 'employee_records_txt'
    print(" Welcome to the Payroll Processing App ")
    print("=================================")
    print("Instructions:")
    print("\nEnter employee information as prompted.")
    print("\nType 'ESC' as the first name to exit.")
    print("\nOvertime (hours > 40) is paid at 1.5x the hourly rate.")
    print("\nDeductions are 25% of gross pay.\n")

    employee_records = []
    print("----Loading Existing Employee Data---")
    employee_records = load_records_from_file(filename)
    while True:
        first_name, last_name = get_employee_name()
        if first_name.upper() == "ESC":       
            break
        employee_id = get_employee_id()
        hours = get_hours_worked()
        rate = get_hourly_rate()
        gross_pay = calculate_gross_pay(hours, rate)
        deductions = calculate_deductions(gross_pay)
        net_pay = calculate_net_pay(gross_pay, deductions)
  
        display_employee_record(first_name, last_name, employee_id, hours, rate, gross_pay, deductions, net_pay)
        record = {
        "first_name": first_name,
        "last_name": last_name,
        "employee_id": employee_id,
        "hours": hours,
        "rate": rate,
        "gross_pay": gross_pay,
        "deductions": deductions,
        "net_pay": net_pay,
        "date": datetime.now()
        }
        employee_records.append(record)

        if employee_records:
            display_all_employess(employee_records)
        total_gross, average_gross, highest_gross, lowest_gross = calculate_payroll_statistics(employee_records)
        display_summary(employee_records, total_gross, average_gross, deductions, net_pay, highest_gross, lowest_gross)
        

        if input("\nSearch by employee ID? (y/n):  ").lower() == 'y':
            employee_id = input("Enter ID:  ")
            results = find_employee_by_id(employee_records, employee_id)
            display_filtered_records(results, f"records for{employee_id}")

        if input("\nSearch by Last Name? (y/n):  ").lower() == 'y':
            name = input("Enter Last Name:  ")
            results = find_employees_by_last_name(employee_records, last_name)
            display_filtered_records(results, f"records for {last_name}")

        display_filtered_records(find_overtime_employees(employee_records),"Overtime Employees (>40 hours)")
        display_filtered_records(find_high_earners(employee_records, 1000),"High Earners (>= 1000)")

        save_to_records_file(employee_records, "w")

    else:
        print("\nNo employees were processed.")
main()