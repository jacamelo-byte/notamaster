# Notamaster

Sistema en consola desarrollado en Python para gestionar estudiantes, registrar asignaturas con sus créditos y notas, modificar datos y materias, evitar materias duplicadas, calcular el P.A.P.A. mediante recursión y detectar alertas de riesgo académico.

## Funcionalidades

* Registro de los estudiantes (código, nombre y contraseña/PIN).
* Inicio de sesión por código y contraseña.
* Registro de materias con número de créditos y calificación que va de (0.0 a 5.0).
* Validación para no repetir materias (sin importar mayúsculas ni espacios extra).
* Modificación de datos del estudiante (nombre o contraseña/PIN) y de materias registradas (nombre sin duplicar, créditos o nota).
* Cálculo del P.A.P.A. ponderado por créditos utilizando una función recursiva (`sumar_ponderado_recursivo`).
* Alerta de riesgo académico cuando el P.A.P.A. es menor a 3.0.

## Ejecución

1. Tener Python 3 instalado.
2. Ejecuta el archivo principal en consola:

```bash
python main.py

