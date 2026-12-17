def read_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


def main() -> None:
    patients = {
        1001: ("Arun Kumar", 35, "Cardiology", 500),
        1002: ("Priya Sharma", 28, "Neurology", 600),
        1003: ("Karthik Raj", 45, "Orthopaedics", 400),
        1004: ("Meena Devi", 32, "Cardiology", 500),
        1005: ("Rahul Kumar", 50, "Neurology", 600),
    }

    # a) Display all records
    print("All Patient Records:")
    for pid, (name, age, dept, fee) in patients.items():
        print(f"{pid} | {name} | {age} | {dept} | Rs. {fee}")

    # a) Patients in a department
    dept_in = input("\nEnter department: ").strip()
    print(f"Patients in {dept_in}:")
    matches = [name for _, (name, _, dept, _) in patients.items() if dept.lower() == dept_in.lower()]
    if matches:
        for name in matches:
            print(name)
    else:
        print("No patients found in this department.")

    # b) Total fees and highest fee payer
    total_fees = sum(v[3] for v in patients.values())
    print("\nTotal Consultation Fees: Rs.", total_fees)

    max_fee = max(v[3] for v in patients.values())
    for pid, (name, _, _, fee) in patients.items():
        if fee == max_fee:
            print(f"Highest fee payer: {name} (ID {pid}) - Rs. {fee}")

    # c) Search by Patient ID
    search_id = read_int("\nEnter Patient ID: ")
    if search_id in patients:
        name, age, dept, fee = patients[search_id]
        print("Name      :", name)
        print("Age       :", age)
        print("Department:", dept)
        print("Fee       : Rs.", fee)
    else:
        print("Patient not found")

    # d) Add a new patient
    new_id = read_int("\nEnter new Patient ID: ")
    new_name = input("Enter name: ").strip()
    new_age = read_int("Enter age: ")
    new_dept = input("Enter department: ").strip()
    new_fee = read_int("Enter consultation fee: ")
    patients[new_id] = (new_name, new_age, new_dept, new_fee)
    print("Patient added successfully")

    # e) Write all records to file
    with open("patient_records.txt", "w", encoding="utf-8") as f:
        for pid, (name, age, dept, fee) in patients.items():
            f.write(f"{pid},{name},{age},{dept},{fee}\n")

    # Read and display records
    print("\nContents of patient_records.txt:")
    with open("patient_records.txt", "r", encoding="utf-8") as f:
        for line in f:
            print(line.strip())

    # Department report
    rep_dept = input("\nEnter department for report: ").strip()
    with open("department_report.txt", "w", encoding="utf-8") as f:
        f.write(f"Department Report: {rep_dept}\n")
        for pid, (name, age, dept, fee) in patients.items():
            if dept.lower() == rep_dept.lower():
                f.write(f"{pid},{name},{age},{dept},{fee}\n")
    print("Department report written to department_report.txt")


if __name__ == "__main__":
    main()
