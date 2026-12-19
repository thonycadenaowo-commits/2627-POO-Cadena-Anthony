# Tarea Semana 3 – Programación Tradicional y POO

**Estudiante:** Anthony Leonel Cadena Torres  
**Asignatura:** Programación Orientada a Objetos  
**Actividad:** Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python.

## Descripción de los programas

### 1. Programación tradicional
El archivo `programacion_tradicional/tradicional.py` permite registrar los datos de una mascota mediante el teclado y mostrar su información. Para organizar el proceso utiliza variables y funciones, sin implementar clases ni objetos.

### 2. Programación orientada a objetos
La carpeta `programacion_poo` contiene dos archivos:
- `mascota.py`: define la clase `Mascota`, con los atributos `nombre`, `especie` y `edad`, y los métodos `mostrar_informacion()` y `hacer_sonido()`.
- `main.py`: solicita los datos de dos mascotas, crea dos objetos de la clase `Mascota` y ejecuta sus métodos.

## Cómo ejecutar los programas

Desde una terminal ubicada en la carpeta del proyecto:

**Programa tradicional**
```bash
python programacion_tradicional/tradicional.py
```

**Programa orientado a objetos**
```bash
python programacion_poo/main.py
```

## Reflexión: diferencias entre ambos enfoques

Al desarrollar los dos programas pude observar que la programación tradicional organiza las instrucciones mediante variables y funciones que realizan tareas específicas. Es una forma directa de resolver problemas pequeños, aunque cuando el sistema crece puede resultar más difícil mantener organizada la información de cada mascota.

Por otro lado, la programación orientada a objetos permite reunir los datos y comportamientos relacionados dentro de una clase. Cada objeto creado a partir de la clase `Mascota` tiene sus propios atributos y puede ejecutar sus métodos. Esto facilita la reutilización del código, la organización y la ampliación del programa.

En conclusión, ambos enfoques permiten resolver el mismo problema, pero la programación orientada a objetos ofrece una estructura más organizada cuando se necesita trabajar con varios elementos que comparten características y comportamientos.
