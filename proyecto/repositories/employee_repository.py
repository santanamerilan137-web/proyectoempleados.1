from models.employee import Employee


class EmployeeRepository:
    """Capa de acceso a datos (almacenamiento en memoria)."""

    def __init__(self):
        self._employees: list[Employee] = []
        self._next_id = 1
        self._seed()

    def _seed(self):
        """Datos iniciales de ejemplo."""
        self.add("Ana Pérez", "Gerente de Ventas")
        self.add("Carlos Rojas", "Desarrollador")

    def get_all(self) -> list[Employee]:
        return list(self._employees)

    def add(self, name: str, position: str) -> Employee:
        employee = Employee(self._next_id, name, position)
        self._employees.append(employee)
        self._next_id += 1
        return employee

    def delete(self, employee_id: int) -> bool:
        for employee in self._employees:
            if employee.id == employee_id:
                self._employees.remove(employee)
                return True
        return False
