# Activity 6.2 Ejercicio de programación 3 y pruebas de unidad

**Student:** A01797147  
**Activity:** 6.2  
**Language:** Python  
**Coding Standard:** PEP-8  
**Tool:** pylint  

---

## Descripción

Esta actividad tiene como objetivo aplicar los fundamentos del desarrollo de pruebas unitarias utilizando Python, así como implementar buenas prácticas de calidad de código, análisis estático y medición de cobertura.

El sistema desarrollado permite la gestión básica de:

- Hoteles
- Clientes
- Reservaciones
- Persistencia de datos en archivos JSON

---

# Objetivos de la Actividad

## 2.18 Explicar los fundamentos del desarrollo de pruebas unitarias

En este proyecto se aplican los siguientes principios:

- Pruebas de unidades en aislamiento
- Casos positivos y negativos
- Manejo de excepciones
- Validación de entradas
- Persistencia de datos
- Separación de responsabilidades
- Medición de cobertura de código

---

## 2.19 Desarrollar pruebas unitarias usando mejores prácticas

Se implementaron pruebas utilizando:

- `unittest`
- `coverage`
- `pylint`
- `flake8`

Se incluyeron múltiples casos negativos para validar:

- Duplicidad de registros
- Elementos inexistentes
- Cancelaciones inválidas
- Falta de disponibilidad
- Archivos inexistentes
- Archivos con formato inválido

---

#  Estructura del Proyecto

A01797147_A6.2/
│
├── src/
│   ├── __init__.py
│   ├── customer.py
│   ├── hotel.py
│   ├── reservation.py
│   └── storage.py
│
├── tests/
│   ├── __init__.py
│   ├── test_customer.py
│   ├── test_hotel.py
│   ├── test_reservation.py
│   └── test_storage.py
│
├── data/
│   ├── customers.json
│   ├── hotels.json
│   └── reservations.json
│
├── results/
│   ├── coverage_report.txt
│   ├── pylint_report.txt
│   └── flake8_report.txt
│
├── htmlcov/
│
├── README.md
└── requirements.txt


---

# Ejecución de Pruebas

Ejecutar pruebas:

```bash
python -m unittest discover -s tests
```


Ejecutar pruebas con cobertura:

```bash
python -m coverage run -m unittest discover -s tests
python -m coverage report
```


Generar reporte HTML:

```bash
python -m coverage html
```


---

# Resultados

- ✔ Pylint: 10.00/10
- ✔ Flake8: Sin errores
- ✔ 29 pruebas unitarias ejecutadas correctamente
- ✔ Cobertura total: 95%

---

# Análisis Estático

Verificación realizada con:

```bash
python -m pylint src
python -m flake8 src
```


El código cumple con los estándares de calidad y estilo PEP-8.

---

# Persistencia

La aplicación utiliza archivos JSON para almacenamiento.

Se manejan correctamente los siguientes escenarios:

- Archivo inexistente (creación automática)
- Archivo con formato inválido
- Manejo de errores de lectura

---

# Buenas Prácticas Aplicadas

- Separación modular (principio de responsabilidad única)
- Manejo adecuado de excepciones
- Validación defensiva
- Pruebas independientes
- Alta cobertura de código
- Cumplimiento de estándares de estilo
- Control de versiones con Git

---

# Conclusión

El proyecto cumple con los objetivos de la actividad al demostrar:

- Comprensión de los fundamentos de pruebas unitarias
- Implementación de casos positivos y negativos
- Uso de herramientas de análisis estático
- Medición y mejora de cobertura de código
- Desarrollo estructurado y profesional

Actividad completada conforme a los lineamientos establecidos.
