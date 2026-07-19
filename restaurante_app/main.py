from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def mostrar_menu() -> None:

    print("\n||| SISTEMA DE RESTAURANTE |||")
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("4. Listar productos")
    print("5. Listar clientes")
    print("0. Salir")


def registrar_producto(restaurante: Restaurante) -> None:

    print("\n--- REGISTRO DE PRODUCTO ---")

    codigo = input("Código: ").strip()
    nombre = input("Nombre: ").strip()
    categoria = input("Categoría: ").strip()

    try:
        precio = float(input("Precio: "))
    except ValueError:
        print("El precio debe ser un valor numérico.")
        return

    if precio <= 0:
        print("El precio debe ser mayor que cero.")
        return

    producto = Producto(
        codigo=codigo,
        nombre=nombre,
        categoria=categoria,
        precio=precio,
    )

    resultado = restaurante.registrar_producto(producto)
    print(resultado)


def registrar_bebida(restaurante: Restaurante) -> None:

    print("\n--- REGISTRO DE BEBIDA ---")

    codigo = input("Código: ").strip()
    nombre = input("Nombre: ").strip()
    categoria = input("Categoría: ").strip()

    try:
        precio = float(input("Precio: "))
    except ValueError:
        print("El precio debe ser un valor numérico.")
        return

    if precio <= 0:
        print("El precio debe ser mayor que cero.")
        return

    tamano = input("Tamaño: ").strip()

    bebida = Bebida(
        codigo=codigo,
        nombre=nombre,
        categoria=categoria,
        precio=precio,
        tamano=tamano,
    )

    resultado = restaurante.registrar_producto(bebida)
    print(resultado)


def registrar_cliente(restaurante: Restaurante) -> None:

    print("\n--- REGISTRO DE CLIENTE ---")

    identificacion = input("Identificación: ").strip()
    nombre = input("Nombre: ").strip()
    correo = input("Correo: ").strip()

    cliente = Cliente(
        identificacion=identificacion,
        nombre=nombre,
        correo=correo,
    )

    resultado = restaurante.registrar_cliente(cliente)
    print(resultado)


def mostrar_productos(restaurante: Restaurante) -> None:
    productos = restaurante.listar_productos()

    if not productos:
        print("\nNo existen productos registrados.")
        return

    print("\n=== PRODUCTOS REGISTRADOS ===")

    for informacion in productos:
        print(informacion)


def mostrar_clientes(restaurante: Restaurante) -> None:

    clientes = restaurante.listar_clientes()

    if not clientes:
        print("\nNo existen clientes registrados.")
        return

    print("\n=== CLIENTES REGISTRADOS ===")

    for informacion in clientes:
        print(informacion)


def main() -> None:

    restaurante = Restaurante()

    while True:
        mostrar_menu()

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_producto(restaurante)

        elif opcion == "2":
            registrar_bebida(restaurante)

        elif opcion == "3":
            registrar_cliente(restaurante)

        elif opcion == "4":
            mostrar_productos(restaurante)

        elif opcion == "5":
            mostrar_clientes(restaurante)

        elif opcion == "0":
            print("\nPrograma finalizado.")
            break

        else:
            print("\nSeleccione una opción válida.")


if __name__ == "__main__":
    main()