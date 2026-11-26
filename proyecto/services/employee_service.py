from models.employee import Employee
from repositories.employee_repository import EmployeeRepository


class EmployeeService:
    """Capa de lógica de negocio. La UI solo habla con esta clase."""

    def __init__(self, repository: EmployeeRepository):
        self._repository = repository

    def get_all_employees(self) -> list[Employee]:
        return self._repository.get_all()

    def create_employee(self, name: str, position: str) -> Employee:
        name = name.strip()
        position = position.strip()

        if not name:
            raise ValueError("El nombre es obligatorio.")
        if not position:
            raise ValueError("El cargo es obligatorio.")

        return self._repository.add(name, position)

    def delete_employee(self, employee_id: int) -> None:
        if not self._repository.delete(employee_id):
            raise ValueError("El empleado no existe.")
