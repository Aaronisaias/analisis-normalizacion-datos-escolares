# 📊 Análisis y Normalización de Datos Escolares

## 📖 Descripción

Este proyecto simula un escenario real de análisis de datos donde se recibe un archivo CSV con **5.000 registros** de una institución educativa.

El objetivo principal es detectar un problema de diseño de datos, normalizar la información y preparar una base de datos optimizada para SQL Server mediante un proceso ETL utilizando Python.

---

# 🚨 Problema

A simple vista, el archivo parece contener 5.000 registros únicos.

Sin embargo, el verdadero desafío consiste en descubrir que gran parte de la información está repetida.

Datos como:

- Profesor
- Aula
- Departamento
- Correo del profesor

aparecen cientos o miles de veces debido a que cada estudiante comparte esos mismos datos.

Esto provoca:

- Redundancia de información.
- Incremento innecesario del tamaño de la base de datos.
- Consultas menos eficientes.
- Riesgo de inconsistencias.
- Dificultad para realizar análisis confiables.

En otras palabras:

> Un dato repetido 1.000 veces no representa 1.000 datos nuevos; representa la misma información almacenada de forma ineficiente.

---

# 🎯 Objetivo

Diseñar un proceso ETL que permita transformar un archivo plano en una estructura de datos normalizada y lista para SQL Server.

---

# ⚙️ Proceso realizado

## 1️⃣ Análisis del conjunto de datos

Se identificaron columnas con información repetitiva y dependencias entre los datos.

---

## 2️⃣ Limpieza de datos

Se eliminaron registros duplicados y se preparó la información para su transformación.

---

## 3️⃣ Normalización

Se separaron las entidades principales para reducir la redundancia y mejorar la integridad de los datos.

---

## 4️⃣ Exportación

Los datos normalizados fueron exportados en formato CSV para su posterior carga en SQL Server.

---

# 🛠 Tecnologías utilizadas

- Python
- Pandas
- SQL Server
- CSV
- ETL (Extract, Transform, Load)

---

# 📂 Estructura del proyecto

```
Analisis_Proyecto/
│
├── consultas.sql
├── datos_normalizados_5000.csv
├── main.py
├── problema_analizar.txt
└── README.md
```

---

# 📈 Habilidades demostradas

- Limpieza de datos
- Análisis Exploratorio de Datos (EDA)
- ETL
- Normalización de datos
- Eliminación de duplicados
- Preparación de datos para SQL Server
- Automatización con Python
- Manipulación de datos con Pandas

---

# 🚀 Resultado

Se transformó un conjunto de datos redundante en una estructura organizada, optimizada y preparada para su almacenamiento y análisis en SQL Server, reduciendo la duplicación de información y mejorando la calidad de los datos.

---

## 👨‍💻 Autor

**Aaron Isaias Medina**

- SQL
- Python (Pandas)
- ETL
- Power BI
- Git & GitHub
