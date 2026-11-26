import tkinter as tk
from tkinter import ttk, messagebox

from services.employee_service import EmployeeService


class AppWindow(tk.Tk):
    """Ventana principal. Solo interactúa con el service, nunca con los datos."""

    def __init__(self, employee_service: EmployeeService):
        super().__init__()
        self.employee_service = employee_service

        self.title("Registro de Empleados")
        self.geometry("600x420")

        self._build_form()
        self._build_treeview()
        self.load_employees()

    # ---------- Construcción de la interfaz ----------
    def _build_form(self):
        form = ttk.LabelFrame(self, text="Nuevo empleado", padding=10)
        form.pack(fill="x", padx=10, pady=10)

        ttk.Label(form, text="Nombre:").grid(row=0, column=0, sticky="w", pady=3)
        self.name_entry = ttk.Entry(form, width=45)
        self.name_entry.grid(row=0, column=1, padx=5, pady=3)

        ttk.Label(form, text="Cargo:").grid(row=1, column=0, sticky="w", pady=3)
        self.position_entry = ttk.Entry(form, width=45)
        self.position_entry.grid(row=1, column=1, padx=5, pady=3)

        ttk.Button(form, text="Crear empleado", command=self.on_create_employee).grid(
            row=2, column=1, sticky="e", pady=8
        )

    def _build_treeview(self):
        frame = ttk.Frame(self)
        frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        columns = ("id", "name", "position")
        self.tree = ttk.Treeview(frame, columns=columns, show="headings")

        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Nombre")
        self.tree.heading("position", text="Cargo")

        self.tree.column("id", width=50, anchor="center", stretch=False)
        self.tree.column("name", width=220)
        self.tree.column("position", width=290)

        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        ttk.Button(
            self, text="Eliminar seleccionado", command=self.on_delete_employee
        ).pack(pady=(0, 10))

    # ---------- Lógica de la interfaz ----------
    def load_employees(self):
        """Limpia el Treeview y lo vuelve a llenar con los datos del service."""
        for item in self.tree.get_children():
            self.tree.delete(item)

        for employee in self.employee_service.get_all_employees():
            self.tree.insert(
                "", tk.END, values=(employee.id, employee.name, employee.position)
            )

    def on_create_employee(self):
        name = self.name_entry.get()
        position = self.position_entry.get()

        try:
            self.employee_service.create_employee(name, position)
        except ValueError as error:
            messagebox.showwarning("Datos inválidos", str(error))
            return

        self.name_entry.delete(0, tk.END)
        self.position_entry.delete(0, tk.END)
        self.load_employees()

    def on_delete_employee(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning(
                "Sin selección", "Selecciona un empleado de la tabla."
            )
            return

        employee_id = int(self.tree.item(selected[0], "values")[0])

        if not messagebox.askyesno("Confirmar", "¿Eliminar el empleado seleccionado?"):
            return

        try:
            self.employee_service.delete_employee(employee_id)
        except ValueError as error:
            messagebox.showwarning("Error", str(error))
            return

        self.load_employees()
