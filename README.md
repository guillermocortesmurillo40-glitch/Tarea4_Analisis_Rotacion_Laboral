# Dashboard de análisis de rotación laboral en IBM HR Analytics

## Descripción del proyecto

Este proyecto presenta un dashboard interactivo desarrollado con Python y Streamlit, basado en el conjunto de datos IBM HR Analytics Employee Attrition & Performance.

El propósito es explorar las características laborales de los empleados e identificar comportamientos relacionados con la rotación del personal. La aplicación permite consultar información mediante filtros por departamento y edad, visualizar indicadores y gráficos, y conocer los resultados de una prueba estadística.

El dashboard está dirigido a directivos y profesionales que necesitan comprender los resultados de manera clara y sencilla, como apoyo para la toma de decisiones relacionadas con la gestión del talento humano.

## Dashboard publicado

Mi dashboard está publicado en: https://a8ssbtywpxbdbbecswwzu7.streamlit.app/.

## Captura de pantalla

![Dashboard de rotación laboral](captura_dashboard.png)

## Principales hallazgos

- El 16,1 % de los empleados dejó la empresa, mientras que el 83,9 % permaneció.
- La edad promedio de quienes se retiraron fue de 33,61 años, frente a 37,56 años de quienes permanecieron.
- Se encontró una relación positiva fuerte entre el nivel del cargo y los ingresos mensuales (r = 0,9503).
- La prueba t de Welch mostró una diferencia estadísticamente significativa entre las edades promedio de ambos grupos.

Estos resultados describen asociaciones y diferencias observadas en los datos, pero no demuestran por sí mismos relaciones de causalidad.

## Archivos del proyecto

- app.py: código principal del dashboard.
- dataset.csv: conjunto de datos utilizado.
- requirements.txt: librerías necesarias.
- README.md: documentación del proyecto.

## Instalación y ejecución local

1. Descargar o clonar el repositorio.
2. Instalar Python.
3. Abrir una terminal en la carpeta del proyecto.
4. Instalar las dependencias con: pip install -r requirements.txt
5. Ejecutar la aplicación con: streamlit run app.py
6. Abrir http://localhost:8501 en el navegador.

## Información académica

- Estudiante: Guillermo Cortes Murillo.
- Curso: Programación para el Análisis de Datos.
- Código: 203008069.
- Grupo: 46.
- Universidad: Universidad Nacional Abierta y a Distancia (UNAD).
- Fecha: 5 de diciembre de 2026.
