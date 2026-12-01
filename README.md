# fundamentos-programacion-fase5
Solución Problema 1 - Evaluación Final POA - Fundamentos de Programación (UNAD)
# Fase 5 - Evaluación Final POA | Fundamentos de Programación (213022)

**Universidad Nacional Abierta y a Distancia (UNAD)**  
**Programa:** Ingeniería de Sistemas  
**Autora:** Yuly Tatiana Valbuena Caceres  

## Descripción del Problema (Problema 1)
Desarrollo de una herramienta en **Python** bajo el paradigma de programación estructurada para evaluar el nivel de compromiso de los clientes en una plataforma digital a partir de una matriz con formato `[ID del Cliente, Duración en segundos, Número de clics]`.

### Lógica de Clasificación
* **Alto:** Duración mayor a 180 segundos **y** más de 8 clics.
* **Bajo:** Duración menor a 60 segundos **o** menos de 3 clics.
* **Medio:** Cualquier otro caso.

## Contenido del Repositorio
* `problema1_fase5.py`: Código fuente en Python con la matriz de prueba, la función modular `calcular_compromiso()` y la generación del informe en consola.

## Ejecución
Para ejecutar el programa en consola:
```bash
python problema1_fase5.py
