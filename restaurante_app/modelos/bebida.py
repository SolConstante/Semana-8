from modelos.producto import Producto


class Bebida(Producto):

    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
        tamano: str,
    ) -> None:

        super().__init__(
            codigo,
            nombre,
            categoria,
            precio,
        )

        self._tamano = tamano

    @property
    def tamano(self) -> str:
        return self._tamano

    def mostrar_informacion(self) -> str:
        return (
            f"[Bebida] Código: {self.codigo} | "
            f"Nombre: {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Tamaño: {self.tamano} | "
            f"Precio: ${self.precio:.2f}"
        )