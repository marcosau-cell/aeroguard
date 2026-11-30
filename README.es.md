# AEROGUARD — Aviation Predictive Maintenance System

[English](README.md) | [Português (Brasil)](README.pt-BR.md) | [日本語](README.ja.md) | [Español](README.es.md)

**Sistema experimental de mantenimiento predictivo aeronáutico, orientado a la investigación y al análisis de datos de motores de aeronaves.**

**Estado:** Fase inicial de investigación y planificación | Proyecto personal de portafolio

## 1. Visión general

AEROGUARD es un proyecto independiente de ingeniería de software que busca investigar cómo el análisis de datos, la inteligencia artificial y el desarrollo de sistemas pueden contribuir al estudio de la seguridad y la fiabilidad en la aviación.

La propuesta consiste en analizar datos históricos y simulados de sensores de motores aeronáuticos, identificar comportamientos anómalos, estudiar patrones de degradación y, en el futuro, estimar la vida útil restante de los componentes (Remaining Useful Life — RUL).

Más allá de crear un panel de visualización, pretendo desarrollar un prototipo integral de investigación, fundamentado en datos científicos, experimentos reproducibles, resultados explicables, pruebas automatizadas y documentación técnica.

## 2. Problema y motivación

Los componentes de una aeronave están sujetos a desgaste y degradación con el paso del tiempo. El análisis de las mediciones de los sensores puede ayudar a identificar cambios en el comportamiento de estos componentes e investigar posibles fallos con antelación.

Sin embargo, el mantenimiento predictivo plantea importantes desafíos, como el ruido en las mediciones, los cambios en las condiciones de funcionamiento, las falsas alarmas, los fallos no detectados y la incertidumbre de las predicciones.

AEROGUARD pretende investigar cómo el procesamiento fiable de datos, los métodos analíticos transparentes y la trazabilidad de los resultados pueden contribuir a abordar estos desafíos.

## 3. Objetivos del proyecto

- Investigar la degradación de motores aeronáuticos mediante conjuntos de datos públicos de investigación.
- Identificar comportamientos anómalos en los sensores y analizar tendencias de degradación.
- Desarrollar y evaluar modelos de estimación de la vida útil restante (RUL).
- Investigar los falsos positivos, los falsos negativos y la incertidumbre de las predicciones.
- Presentar las evidencias y limitaciones que sustentan los resultados de los análisis.
- Mantener experimentos reproducibles y un historial trazable de los análisis realizados.

## 4. Conjunto de datos científico

La investigación inicial utilizará **NASA C-MAPSS (Commercial Modular Aero-Propulsion System Simulation)**, un conjunto de datos publicado por la NASA que contiene mediciones de sensores y trayectorias simuladas de degradación de motores turbofán.

Los primeros experimentos se realizarán con el subconjunto **FD001**, lo que permitirá establecer una base de referencia más sencilla y reproducible antes de investigar condiciones de funcionamiento más complejas.

Los datos representan el comportamiento de motores simulados, no la telemetría de aeronaves reales en operación.

## 5. Tecnologías propuestas

| Tecnología | Finalidad |
| --- | --- |
| Angular | Desarrollo del frontend y visualización interactiva de datos. |
| NestJS | Backend, API REST y lógica de negocio. |
| TypeScript | Lenguaje principal de desarrollo de la aplicación. |
| PostgreSQL | Almacenamiento relacional de los datos de sensores y de los resultados de los análisis. |
| Python | Procesamiento de datos, análisis estadístico y futuros modelos de aprendizaje automático. |
| Docker | Entornos reproducibles de desarrollo y despliegue. |
| GitHub Actions | Integración continua y ejecución automatizada de pruebas. |
| Infraestructura en la nube | Alojamiento y demostración pública futura, con proveedor por determinar. |

La arquitectura se definirá progresivamente, teniendo en cuenta los resultados de la investigación, los requisitos del sistema y los recursos computacionales disponibles. Las tecnologías complementarias se adoptarán únicamente cuando exista una justificación técnica.

## 6. Primer prototipo (MVP) — Monitorización de motores

La primera versión se centrará en la comprensión, la validación y la visualización de los datos antes de implementar modelos predictivos.

- Importar y validar los registros de NASA C-MAPSS FD001.
- Almacenar los datos estructurados de motores y sensores en PostgreSQL.
- Consultar el historial individual de cada motor simulado mediante una API REST.
- Visualizar las mediciones de los sensores y sus tendencias a lo largo de los ciclos de funcionamiento.
- Registrar los hallazgos de los análisis y documentar sus limitaciones.

## 7. Plan de desarrollo

| Fase | Entregables previstos |
| --- | --- |
| 01 — Investigación y descubrimiento (actual) | Fundamentos del mantenimiento aeronáutico, revisión de la literatura científica y exploración del conjunto de datos. |
| 02 — Ingeniería de datos | Importación, validación, transformación y modelado relacional de datos. |
| 03 — Desarrollo de la aplicación | API REST, frontend, monitorización de motores y visualización de sensores. |
| 04 — Análisis predictivo | Modelos estadísticos de referencia, detección de anomalías y estimación de RUL. |
| 05 — Evaluación y explicabilidad | Evaluación de modelos, análisis de errores, incertidumbre y trazabilidad. |
| 06 — Publicación y calidad profesional | Pruebas automatizadas, CI/CD, despliegue y documentación técnica. |

## 8. Metodología de evaluación

Los experimentos futuros compararán modelos sencillos de referencia con enfoques más avanzados. Las estimaciones de la vida útil restante se evaluarán mediante métricas como el error absoluto medio (MAE) y la raíz del error cuadrático medio (RMSE).

El rendimiento de las alertas se evaluará mediante métricas de clasificación adecuadas cuando se disponga de una definición justificada de los eventos y de etiquetas de referencia.

Los conjuntos de entrenamiento, validación y prueba se separarán adecuadamente por motor para reducir el riesgo de fuga de información (data leakage). Se documentarán los resultados, las hipótesis, las versiones de los modelos y las limitaciones experimentales. En esta fase aún no se dispone de resultados de rendimiento que presentar.

## 9. Estado actual

El proyecto se encuentra en la fase de investigación y descubrimiento. Ya se ha obtenido el conjunto de datos de la NASA, y los estudios iniciales se centran en las estrategias de mantenimiento, la detección de anomalías, la degradación de componentes y el concepto de vida útil restante.

El MVP, la arquitectura de la aplicación, las pruebas automatizadas, los modelos predictivos y el despliegue público son entregables previstos que todavía no se han implementado ni validado.

## 10. Acerca del desarrollador

Actualmente curso Desarrollo Full Stack en el SENAI, en colaboración con Petrobras. También he cursado cinco semestres de Ciencias de la Computación, carrera universitaria que actualmente tengo interrumpida.

AEROGUARD es un proyecto personal e independiente del curso, con el que pretendo profundizar mis conocimientos en arquitectura de software, bases de datos relacionales, Python, ingeniería de datos, aprendizaje automático y buenas prácticas profesionales de desarrollo.

Mi objetivo es participar activamente en todas las etapas, desde la investigación y la planificación hasta la implementación, las pruebas y la documentación, comprendiendo las decisiones técnicas que se tomen durante el desarrollo.

También pretendo utilizar el proyecto como parte de mi portafolio profesional para futuras oportunidades en Brasil, Japón y otros países.

## 11. Seguridad y limitaciones

AEROGUARD es un prototipo experimental de carácter educativo y científico. No cuenta con certificación aeronáutica, no es una herramienta operativa de mantenimiento y no debe utilizarse para tomar decisiones reales de mantenimiento o aeronavegabilidad.

El proyecto no sustituye a ingenieros, profesionales cualificados, procedimientos de mantenimiento aprobados ni sistemas certificados.

## 12. Referencias iniciales

- [NASA — C-MAPSS Jet Engine Simulated Data](https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data)
- [NASA — Prognostics Center of Excellence Data Set Repository](https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/)
- Saxena et al. (2008). [Damage Propagation Modeling for Aircraft Engine Run-to-Failure Simulation](https://doi.org/10.1109/PHM.2008.4711414).

---

**Visión a largo plazo:** construir un prototipo de investigación reproducible que demuestre cómo la ingeniería de software y el análisis responsable de datos pueden contribuir al estudio del mantenimiento, la seguridad y la fiabilidad aeronáutica.

*Pensar en grande, empezar por lo pequeño y evolucionar continuamente.*
