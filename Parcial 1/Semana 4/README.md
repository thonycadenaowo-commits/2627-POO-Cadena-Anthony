# Sistema de gestion - Gran Chifa Chino Juan

**Estudiante:** Anthony Leonel Cadena Torres  
**Asignatura:** Programacion Orientada a Objetos  
**Actividad:** Semana 4

## Descripcion del proyecto

Este proyecto es un programa sencillo para representar algunas operaciones de un restaurante de comida china. Permite organizar productos del menu, registrar clientes y guardar pedidos.

## Estructura del proyecto

```text
Entrega_Chifa_Anthony/
├── restaurante_app/
│   ├── modelos/
│   │   ├── __init__.py
│   │   ├── cliente.py
│   │   └── producto.py
│   ├── servicios/
│   │   ├── __init__.py
│   │   └── restaurante.py
│   └── main.py
└── README.md
```

## Descripcion de los archivos

- `modelos/producto.py`: contiene la clase `Producto`, con nombre, precio y categoria.
- `modelos/cliente.py`: contiene la clase `Cliente`, con nombre y telefono.
- `servicios/restaurante.py`: contiene la clase `Restaurante`, que administra el menu, los clientes y los pedidos.
- `main.py`: crea los objetos y ejecuta un ejemplo del funcionamiento del sistema.

## Como ejecutar el programa

1. Abrir la carpeta `restaurante_app` en Visual Studio Code.
2. Abrir el archivo `main.py`.
3. Ejecutar el archivo con Python.

Tambien se puede ejecutar desde una terminal ubicada dentro de `restaurante_app` con:

```bash
python main.py
```

## Importancia de la modularizacion

La modularizacion permite separar el programa en archivos segun la responsabilidad de cada clase. De esta manera, el codigo queda mas ordenado y resulta mas sencillo de comprender, corregir y ampliar.

## Nota

Los precios incluidos son valores de ejemplo para demostrar el funcionamiento del sistema; no representan necesariamente los precios actuales del restaurante.
