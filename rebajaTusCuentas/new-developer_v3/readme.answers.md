# RebajaTusCuentas.com — Technical Test Answers

## 1️⃣ Documentación e investigación (RTFM / LMGTFY)

Archivo: [`rtlf_lmgtfy.md`](./rtlf_lmgtfy.md)

- Última vez que usé **RTFM**: 2025 (para revisar documentación oficial de Microsoft Power Platform).
- Última vez que usé **LMGTFY**: 2025 (para buscar compatibilidades entre versiones de Python y también compatibilidades en herramientas low-code n8n, ottoKit, Zapier).
- **Sistema operativo:** Windows 11, Linux, iOS.
- **Lenguajes:** Python, JavaScript, SQL básico, Bash, HTML, CSS

---

## 2️⃣ Automatización y CI

Se implementó un flujo de **automatización con Docker + CI/CD (GitLab CI)**.

- El **Dockerfile** ejecuta automáticamente:
  - `flake8` (linter)
  - `pytest` (tests unitarios)
- El pipeline (`.gitlab-ci.yml`) ejecuta esas mismas tareas en GitLab.

El código fuente se encuentra en la carpeta [`two_sum/`](./two_sum/).

---

## 3️⃣ Portafolio de desarrollador

Algunos proyectos propios (de ejemplo):

1. **CV Online + Portafolio con proyectos deployados:** desarrollos web, RPA y trainners IA. Las tecnologías usadas para hacer esta web fueron HTML, CSS, Material Icon y JavaScript
https://orianasoledadg.netlify.app/pages/portfolio

2. **Conciliación Bancaria:** Desarrollé una aplicación en excel para automatizar el proceso de conciliación bancaria, facilitando la comparación y validación de movimientos entre el Libro Mayor contable y los extractos bancarios. Tech: VBA
https://github.com/Malibu54/Conciliacion-Bancaria

2. **Sistema de Reserva de Vuelos:** Sistema completo de gestión y reserva de vuelos desarrollado en Python con interfaz gráfica Tkinter, incluyendo manejo de fechas, validaciones y gestión de datos de pasajeros.
https://github.com/Malibu54/Sistema-de-reserva-de-Vuelos

--- 

## 4️⃣ Algoritmo — Buscar par de suma igual a objetivo

Archivo: [`two_sum/two_sum.py`](./two_sum/two_sum.py)  
Tests: [`tests/test_two_sum.py`](./tests/test_two_sum.py)

### Descripción

Dado un arreglo **ordenado ascendentemente**, encontrar el **par de números cuya suma sea igual** a un valor dado (`target`).

**Ejemplo:**
```text
[2,3,6,7], sum = 9 → OK, par (3,6)
[1,3,3,7], sum = 9 → No hay par válido
