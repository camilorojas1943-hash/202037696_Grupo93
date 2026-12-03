# 202037696_Grupo93

Proyecto integrado del curso **Lenguajes Interpretados (202037696)** de la
Universidad Nacional Abierta y a Distancia (UNAD), Escuela de Ciencias
Básicas, Tecnología e Ingeniería (ECBTI).

El repositorio reúne los módulos de control y los diccionarios de datos que
cada integrante desarrolló en las Tareas 2 y 3, integrados en un solo sistema
de software y normalizados bajo el estándar **PEP 8**. El trabajo se desarrolla
con la metodología de **Aprendizaje Basado en Retos (ABR)**.

## Integrantes y roles

| Rol | Integrante | Usuario de GitHub |
|---|---|---|
| Líder de Integración | Camilo Rojas Luna | camilorojas1943-hash |
| Auditor PEP 8 | Franlei Ivan Fonseca Cruz | Franlei-Ivan-Fonseca |
| Redactor Técnico | Heiber Alexis Vega Prada | (pendiente) |
| Revisor de Calidad | Brayan Alexander Ramírez Ibáñez | (pendiente) |

## Módulos del sistema

| Archivo | Tarea | Escenario | Descripción | Autor |
|---|---|---|---|---|
| `tarea2_control_flujo_bioetanol.py` | 2 | 4 | Control de flujo en destiladora de bioetanol con flujómetro electromagnético. Regula el caudal entre 12 y 18 L/min y descarta el lote ante turbulencia sostenida (> 25 L/min). | Franlei Ivan Fonseca Cruz |
| `tarea3_consulta_mpu6050.py` | 3 | 2 | Mapa de registros del sensor MPU-6050 como diccionario anidado, con consulta segura mediante `.get()` y límite de intentos. | Franlei Ivan Fonseca Cruz |

Los módulos de los demás integrantes se agregarán a esta tabla a medida que
se integren al repositorio.

## Cómo ejecutar los módulos

Se requiere Python 3.10 o superior. No se necesitan librerías externas.

```bash
python tarea2_control_flujo_bioetanol.py
python tarea3_consulta_mpu6050.py
```

El módulo de la Tarea 3 es interactivo: pide una dirección hexadecimal
(por ejemplo `0x3B`) o el nombre de un registro (por ejemplo `PWR_MGMT_1`).
Para terminar, se escribe `salir`.

## Estándar de estilo (PEP 8)

Todo el código del repositorio sigue estas reglas comunes:

- Indentación de 4 espacios, sin tabulaciones.
- Variables y funciones en `snake_case`; constantes en `MAYUSCULAS`.
- Líneas de máximo 79 caracteres.
- Espacios alrededor de los operadores y después de las comas.
- Dos líneas en blanco antes de cada función.

El cumplimiento se verifica con la herramienta `pycodestyle`:

```bash
pip install pycodestyle
pycodestyle *.py
```

Si el comando no muestra ningún mensaje, el código cumple PEP 8.
