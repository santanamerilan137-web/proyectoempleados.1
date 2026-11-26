# Registro de empleados (arquitectura por capas)

Arrancar: `python3 -B main.py`

Flujo: UI (AppWindow) -> Service (EmployeeService) -> Repository (EmployeeRepository) -> Model (Employee)

Funcionalidad: listar empleados en un Treeview (id, nombre, cargo), crear nuevos
empleados con un formulario de dos campos y eliminar el empleado seleccionado.
