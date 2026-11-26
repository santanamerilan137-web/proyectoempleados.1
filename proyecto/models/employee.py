class Employee:
    """Modelo de dominio: representa un empleado de la empresa."""

    def __init__(self, id: int, name: str, position: str):
        self.id = id
        self.name = name
        self.position = position

    def __repr__(self) -> str:
        return f"Employee(id={self.id}, name={self.name!r}, position={self.position!r})"
