from repositories.employee_repository import EmployeeRepository
from services.employee_service import EmployeeService
from ui.app_window import AppWindow


def main():
    repository = EmployeeRepository()
    service = EmployeeService(repository)
    app = AppWindow(service)
    app.mainloop()


if __name__ == "__main__":
    main()