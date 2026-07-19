# Restaurante App

## Estudiante

Damiana Soledad Constante Gallo

## Descripción

Sistema desarrollado en Python utilizando Programación Orientada a Objetos para registrar productos, bebidas y clientes de un restaurante.

## Estructura

restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── bebida.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py

## Responsabilidad de las clases

Producto:
Representa un producto del restaurante.

Bebida:
Hereda de Producto y agrega el atributo tamaño.

Cliente:
Representa la información de un cliente.

Restaurante:
Administra los registros y listados.

main.py:
Controla el menú y la interacción con el usuario.

## Principios SOLID

### SRP

Cada clase tiene una única responsabilidad.

### OCP

La clase Bebida amplía Producto sin modificar el funcionamiento del sistema.

### LSP

Los objetos Bebida pueden utilizarse como Producto gracias al polimorfismo.

## Ejecución

Ejecutar:

python main.py

## Reflexión

La aplicación de los principios SOLID permitió desarrollar un sistema más ordenado y sencillo de mantener. El proyecto se organizó en módulos independientes, incorporó las clases Producto, Bebida, Cliente y Restaurante, aplicó herencia y polimorfismo, realizó validaciones para evitar datos duplicados y utilizó un menú interactivo. Además, la lógica del programa se mantuvo separada de la interacción con el usuario, cumpliendo con los requisitos establecidos para la actividad.