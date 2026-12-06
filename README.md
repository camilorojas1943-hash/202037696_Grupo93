# 202037696_Grupo93

Proyecto integrado del curso **Lenguajes Interpretados (202037696)** de la Universidad Nacional Abierta y a Distancia (UNAD), Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI).

El repositorio reúne los módulos de control y los diccionarios de registros desarrollados por los integrantes del grupo durante las Tareas 2 y 3. El trabajo contempla la integración de los programas, el control de versiones mediante GitHub y la normalización del código bajo el estándar **PEP 8**.

La actividad se desarrolla con la metodología de **Aprendizaje Basado en Retos (ABR)**.

## Autoría

| Integrante | Rol | Usuario de GitHub |
|---|---|---|
| Camilo Rojas Luna | Líder de Integración | camilorojas1943-hash |
| Franlei Ivan Fonseca Cruz | Auditor PEP 8; apoyo en integración y documentación | Franlei-Ivan-Fonseca |

## Módulos del sistema

| Archivo | Tarea | Escenario | Descripción |
|---|---|---|---|
| `tarea2_control_flujo_bioetanol.py` | 2 | 4 | Control de flujo en destiladora de bioetanol con flujómetro electromagnético. Regula el caudal entre 12 y 18 L/min y descarta el lote ante turbulencia sostenida (> 25 L/min). |
| `tarea3_consulta_mpu6050.py` | 3 | 2 | Mapa de registros del sensor MPU-6050 como diccionario anidado, con consulta segura mediante `.get()` y límite de intentos. |
| `tarea2_control_autoclave.py` | 2 | 1 | Control de temperatura de un autoclave de alimentos mediante sensor MAX31855. Incluye condiciones de calentamiento, mantenimiento, enfriamiento y parada de seguridad. |
| `tarea3_consulta_bme680.py` | 3 | 1 | Diccionario anidado de registros del sensor BME680, con consulta mediante `.get()` y límite de tres intentos. |

## Cómo ejecutar los módulos

Se requiere Python 3.10 o superior. No se necesitan librerías externas para los módulos descritos.

```bash
python tarea2_control_flujo_bioetanol.py
python tarea3_consulta_mpu6050.py
python tarea2_control_autoclave.py
python tarea3_consulta_bme680.py
```

El módulo de consulta BME680 permite consultar los registros definidos en el diccionario y limita los intentos de búsqueda.

## Estándar de estilo (PEP 8)

La revisión del código contempla las siguientes reglas:

- Indentación de 4 espacios, sin tabulaciones.
- Variables y funciones en `snake_case`; constantes en `MAYUSCULAS`.
- Líneas de máximo 79 caracteres.
- Espacios alrededor de los operadores y después de las comas.
- Dos líneas en blanco antes de cada función.

El cumplimiento se puede verificar con la herramienta `pycodestyle`:

```bash
pip install pycodestyle
pycodestyle *.py
```

Si el comando no muestra ningún mensaje, los archivos examinados no presentan errores detectados por esa herramienta.
