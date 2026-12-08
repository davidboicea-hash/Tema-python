import os
import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import matplotlib.pyplot as plt

from employee import Employee, emp1
from manager import Manager


class TemaPythonApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tema Python - David Boicea (Echipa 23)")
        self.root.geometry("680x520")

        # Date initiale conforme cu cerintele (X=5, Y=6, departament 23_Boicea_Mihart)
        self.mgr1 = Manager(
            name="David Boicea",
            salary=8500,
            tasks={"Implementare modul autentificare": "In progress"},
            position="Team Lead",
            department="23_Boicea_Mihart"
        )
        self.emp2 = Employee("Bianca Mihart", 6000)

        self.managers = [self.mgr1]
        self.employees = [emp1, self.emp2]

        # Creare sistem de Tab-uri
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.tab1 = ttk.Frame(notebook)
        self.tab2 = ttk.Frame(notebook)

        notebook.add(self.tab1, text="Ex. 1: Employee & Manager")
        notebook.add(self.tab2, text="Ex. 2: Analiza Grafica (CSV)")

        self._build_tab1()
        self._build_tab2()

    # ================= TAB 1: EXERCITIUL 1 =================
    def _build_tab1(self):
        # Frame formular adaugare Manager
        form_frame = ttk.LabelFrame(self.tab1, text="Adauga un Manager nou (Departament: 23_Boicea_Mihart)")
        form_frame.pack(fill="x", padx=10, pady=8)

        ttk.Label(form_frame, text="Nume:").grid(row=0, column=0, padx=5, pady=4, sticky="w")
        self.entry_name = ttk.Entry(form_frame, width=25)
        self.entry_name.grid(row=0, column=1, padx=5, pady=4)

        ttk.Label(form_frame, text="Salariu:").grid(row=0, column=2, padx=5, pady=4, sticky="w")
        self.entry_salary = ttk.Entry(form_frame, width=15)
        self.entry_salary.grid(row=0, column=3, padx=5, pady=4)

        ttk.Label(form_frame, text="Pozitie:").grid(row=1, column=0, padx=5, pady=4, sticky="w")
        self.entry_pos = ttk.Entry(form_frame, width=25)
        self.entry_pos.insert(0, "Dev")
        self.entry_pos.grid(row=1, column=1, padx=5, pady=4)

        ttk.Label(form_frame, text="Task (Nume:Status):").grid(row=1, column=2, padx=5, pady=4, sticky="w")
        self.entry_task = ttk.Entry(form_frame, width=25)
        self.entry_task.insert(0, "Code Review:New")
        self.entry_task.grid(row=1, column=3, padx=5, pady=4)

        btn_add = ttk.Button(form_frame, text="Creeaza Manager", command=self.add_manager)
        btn_add.grid(row=2, column=0, columnspan=4, pady=6)

        # Frame butoane actiuni
        action_frame = ttk.Frame(self.tab1)
        action_frame.pack(fill="x", padx=10, pady=4)

        ttk.Button(action_frame, text="Afiseaza Manageri (display_employee)", command=self.show_managers).pack(side="left", padx=4)
        ttk.Button(action_frame, text="Afiseaza Angajati (display_employee)", command=self.show_employees).pack(side="left", padx=4)
        ttk.Button(action_frame, text="Verifica Contoare", command=self.show_counts).pack(side="left", padx=4)

        # Zona de afisare tip consola
        self.output_text = tk.Text(self.tab1, height=16, bg="#1e1e1e", fg="#d4d4d4", font=("Consolas", 10))
        self.output_text.pack(fill="both", expand=True, padx=10, pady=8)

        self.log("Interfata initializata cu succes. (X=5 => display_employee afiseaza valorile taskurilor)\n")
        self.show_counts()

    def log(self, message):
        self.output_text.insert(tk.END, message + "\n")
        self.output_text.see(tk.END)

    def add_manager(self):
        name = self.entry_name.get().strip()
        salary_str = self.entry_salary.get().strip()
        pos = self.entry_pos.get().strip()
        task_raw = self.entry_task.get().strip()

        if not name or not salary_str:
            messagebox.showwarning("Date incomplete", "Introdu cel putin numele si salariul!")
            return

        try:
            salary = float(salary_str)
        except ValueError:
            messagebox.showerror("Eroare", "Salariul trebuie sa fie un numar!")
            return

        if ":" in task_raw:
            t_name, t_status = task_raw.split(":", 1)
            tasks_dict = {t_name.strip(): t_status.strip()}
        else:
            tasks_dict = {task_raw or "Task implicit": "New"}

        new_mgr = Manager(
            name=name,
            salary=salary,
            tasks=tasks_dict,
            position=pos or "Team Lead",
            department="23_Boicea_Mihart"
        )
        self.managers.append(new_mgr)
        self.log(f"[+] Manager adaugat: {name} ({pos}) | Departament: 23_Boicea_Mihart")
        self.entry_name.delete(0, tk.END)
        self.entry_salary.delete(0, tk.END)

    def show_managers(self):
        self.log("\n--- Apel display_employee() pentru Manageri (X%6 == 5) ---")
        for mgr in self.managers:
            self.log(f"Manager [{mgr.name}] -> Task values: {list(mgr.tasks.values())}")

    def show_employees(self):
        self.log("\n--- Apel display_employee() pentru Employee ---")
        for emp in self.employees:
            self.log(f"Name : {emp.name} , Salary: {emp.salary}")

    def show_counts(self):
        self.log("\n--- Contoare Curente ---")
        self.log(f"empCount (prin instanta Employee): {emp1.empCount}")
        self.log(f"empCount (prin instanta Manager):  {self.mgr1.empCount}")
        self.log(f"mgr_count (clasa Manager):         {Manager.mgr_count}")

    # ================= TAB 2: EXERCITIUL 2 =================
    def _build_tab2(self):
        info_label = ttk.Label(
            self.tab2,
            text="Vizualizare date din data.csv\nParametri: X = 5 (David) => X%6 == 5 (verde, albastru, diamant) | Y = 6 (Boicea)",
            justify="center",
            font=("Segoe UI", 10, "bold")
        )
        info_label.pack(pady=20)

        btn_frame = ttk.Frame(self.tab2)
        btn_frame.pack(pady=10)

        ttk.Button(
            btn_frame,
            text="1. Ploteaza TOATE valorile (Durata, Puls, MaxPuls, Calorii)",
            width=55,
            command=lambda: self.plot_csv(mode="all")
        ).pack(pady=8)

        ttk.Button(
            btn_frame,
            text="2. Ploteaza PRIMELE X=5 valori (Durata, Puls, Calorii)",
            width=55,
            command=lambda: self.plot_csv(mode="first_x")
        ).pack(pady=8)

        ttk.Button(
            btn_frame,
            text="3. Ploteaza ULTIMELE Y=6 valori (Durata & Puls - Verde/Albastru, Diamant)",
            width=55,
            command=lambda: self.plot_csv(mode="last_y")
        ).pack(pady=8)

    def _load_df(self):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        csv_path = os.path.join(base_dir, "data.csv")
        if not os.path.exists(csv_path):
            messagebox.showerror("Fisier lipsa", f"Nu am gasit fisierul data.csv in:\n{base_dir}")
            return None
        return pd.read_csv(csv_path)

    def plot_csv(self, mode):
        df = self._load_df()
        if df is None:
            return

        X, Y = 5, 6

        if mode == "all":
            df[["Durata", "Puls", "MaxPuls", "Calorii"]].plot(kind="line")
            plt.title("1. Toate valorile (Durata, Puls, MaxPuls, Calorii)")
            plt.xlabel("Index inregistrare")
            plt.ylabel("Valoare")
            plt.grid(True)

        elif mode == "first_x":
            df[["Durata", "Puls", "Calorii"]].head(X).plot(kind="line", marker="o")
            plt.title(f"2. Primele X={X} valori (Durata, Puls, Calorii)")
            plt.xlabel("Index inregistrare")
            plt.ylabel("Valoare")
            plt.grid(True)

        elif mode == "last_y":
            last_y = df[["Durata", "Puls"]].tail(Y)
            plt.figure()
            plt.plot(last_y.index, last_y["Durata"], color="green", marker="D", label="Durata")
            plt.plot(last_y.index, last_y["Puls"], color="blue", marker="D", label="Puls")
            plt.title(f"3. Ultimele Y={Y} valori (Durata & Puls) - X%6==5")
            plt.xlabel("Index inregistrare")
            plt.ylabel("Valoare")
            plt.grid(True)
            plt.legend()

        plt.show()


if __name__ == "__main__":
    root = tk.Tk()
    app = TemaPythonApp(root)
    root.mainloop()