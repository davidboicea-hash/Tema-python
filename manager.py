from employee import Employee, emp1


class Manager(Employee):
    """Clasa derivata din Employee pentru gestionarea managerilor"""
    mgr_count = 0

    def __init__(self, name, salary, tasks, position, department):
        super().__init__(name, salary)
        self.tasks = tasks
        self.position = position
        self.department = department
        Manager.mgr_count += 1

    def display_employee(self):
        # X = 5 (David) => X % 6 == 5 => afiseaza doar valorile de taskuri
        print("Task values:", list(self.tasks.values()))

    def __del__(self):
        Manager.mgr_count -= 1
        super().__del__()


if __name__ == "__main__":
    # X = 5 (David), Y = 6 (Boicea)
    # Numar obiecte Manager: Y // 5 = 6 // 5 = 1
    # Numar taskuri per Manager: Y // 6 = 6 // 6 = 1
    # Department: 23_Boicea_Mihart

    mgr1 = Manager(
        name="David Boicea",
        salary=8500,
        tasks={"Implementare modul autentificare": "In progress"},
        position="Team Lead",
        department="23_Boicea_Mihart"
    )

    # Cream inca un obiect Employee pentru demonstratie (pe langa emp1 importat din employee.py)
    emp2 = Employee("Bianca Mihart", 6000)

    managers = [mgr1]
    employees = [emp1, emp2]

    print("--- Afisare obiecte Manager ---")
    for mgr in managers:
        mgr.display_employee()

    print("\n--- Afisare obiecte Employee ---")
    for emp in employees:
        emp.display_employee()

    print("\n--- Afisare atribut empCount (emp_count) ---")
    print("empCount accesat prin instanta Employee (emp1):", emp1.empCount)
    print("empCount accesat prin instanta Manager (mgr1):", mgr1.empCount)
    print("mgr_count accesat prin clasa Manager:", Manager.mgr_count)