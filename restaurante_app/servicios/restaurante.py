from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    
    def __init__(self) -> None:
        self._productos: list[Producto] = []
        self._clientes: list[Cliente] = []

    def registrar_producto(
        self,
        producto: Producto,
    ) -> str:

        if self._buscar_producto_por_codigo(producto.codigo) is not None:
            return (
                f"Ya existe un producto con el código "
                f"{producto.codigo}."
            )

        self._productos.append(producto)

        return f'El producto "{producto.nombre}" fue registrado.'

    def registrar_cliente(
        self,
        cliente: Cliente,
    ) -> str:
    
        if (
            self._buscar_cliente_por_identificacion(
                cliente.identificacion
            )
            is not None
        ):
            return (
                "Ya existe un cliente con la identificación "
                f"{cliente.identificacion}."
            )

        self._clientes.append(cliente)

        return f'El cliente "{cliente.nombre}" fue registrado.'

    def listar_productos(self) -> list[str]:
        
        return [
            producto.mostrar_informacion()
            for producto in self._productos
        ]

    def listar_clientes(self) -> list[str]:

        return [
            cliente.mostrar_informacion()
            for cliente in self._clientes
        ]

    def _buscar_producto_por_codigo(
        self,
        codigo: str,
    ) -> Producto | None:
        
        for producto in self._productos:
            if producto.codigo == codigo:
                return producto

        return None

    def _buscar_cliente_por_identificacion(
        self,
        identificacion: str,
    ) -> Cliente | None:

        for cliente in self._clientes:
            if cliente.identificacion == identificacion:
                return cliente

        return None