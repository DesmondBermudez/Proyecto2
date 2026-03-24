# 🎬 MOVIE INSIGHTS DASHBOARD

<div align="center">
  
  ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
  ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
  ![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
  ![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
  
  <p align="center">
    <strong>Análisis Exploratorio Interactivo del Catálogo TMDB</strong><br>
    Dashboard profesional para visualizar y explorar datos de películas
  </p>
  
  ![Version](https://img.shields.io/badge/version-1.0.0-blue)
  ![License](https://img.shields.io/badge/license-MIT-green)
  ![Status](https://img.shields.io/badge/status-active-success)
  
</div>

---

## 📋 Tabla de Contenidos

- [🎯 Descripción](#-descripción)
- [✨ Características](#-características)
- [🏗️ Estructura del Proyecto](#️-estructura-del-proyecto)
- [📦 Instalación](#-instalación)
- [🚀 Uso](#-uso)
- [📊 Visualizaciones](#-visualizaciones)
- [🛠️ Tecnologías Utilizadas](#️-tecnologías-utilizadas)
- [📁 Dataset](#-dataset)
- [🤝 Contribuciones](#-contribuciones)
- [📄 Licencia](#-licencia)

---

## 🎯 Descripción

**Movie Insights Dashboard** es una aplicación web interactiva construida con Streamlit que permite realizar análisis exploratorio de datos (EDA) sobre el catálogo de películas de TMDB (The Movie Database). El dashboard ofrece visualizaciones dinámicas, filtros interactivos y métricas clave para entender tendencias en la industria cinematográfica.

### 🎨 Estilo Visual

El dashboard presenta un diseño moderno y oscuro con:
- Paleta de colores profesional (negro, gris oscuro, acento dorado)
- Tarjetas KPI con animaciones sutiles
- Gráficos interactivos con Plotly
- Diseño responsive y adaptable

---

## ✨ Características

### 🔍 Funcionalidades Principales

| Módulo | Descripción |
|--------|-------------|
| **📊 Distribuciones** | Histogramas interactivos, boxplots comparativos y detección de outliers |
| **🔥 Correlaciones** | Matriz de correlación térmica y gráficos de dispersión con líneas de tendencia |
| **🏆 Rankings** | Top N películas por popularidad, votos o calificación |
| **🌐 Idiomas** | Análisis por idioma original con gráficos de barras y evolución temporal |
| **📅 Temporal** | Series temporales de estrenos, análisis mensual y tendencias anuales |

### 🎛️ Controles Interactivos

- **Filtros globales**: Rango de años, idioma original
- **Controles dinámicos**: Bins de histograma, top N películas
- **Selección de variables**: Ejes X/Y para scatter plots
- **Subida de archivos**: Soporte para datasets CSV personalizados

### 📈 Métricas en Tiempo Real

- Total de películas en el dataset filtrado
- Popularidad media
- Calificación promedio
- Porcentaje de valores nulos
- Conteo de ceros

---

## 🏗️ Estructura del Proyecto
Proyecto2/  
├── 📁 dashboard/  
│ ├── app.py # Aplicación principal Streamlit  
│   
│  
├── 📁 src/  
│ ├── 📁 eda/  
│ │ └── ProcesadorEDA.py # Lógica de procesamiento de datos    
│ │  
│ └── 📁 helpers/  
│ └── Utilidades.py # Funciones auxiliares  
│ │  
│ └── 📁 cargaDatos/  
│ └── CargadorDatos.py # Carga y gestión de datos  
│ │
│ └── 📁 visualizacion/  
│ └── visualizacion.py # Carga y gestión de datos 
│ └── main.py
│  
│  
├── 📁 data/  
│ ├── raw/ # Datos originales  
│ └── processed/ # Datos procesados  
│  
├── 📁 notebooks/ # Jupyter notebooks exploratorios  
│
└── README.md # Este archivo
text

### 📦 Clases Principales

#### `CargadorDatos`
- Carga de archivos CSV
- Gestión de propiedades del DataFrame
- Métodos para obtener estadísticas básicas

#### `ProcesadorEDA`
- Limpieza de datos (eliminar columnas, nulos)
- Conversión de tipos
- Detección de outliers
- Análisis de consistencia

#### `Visualizacion`
- Histogramas interactivos
- Gráficos de barras horizontales/verticales
- Scatter plots con regresión
- Mapas de calor
- Gráficos de pastel
- Boxplots comparativos
- Gráficos de área

---

## 📦 Instalación

### Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Git (opcional, para clonar el repositorio)

### Pasos de Instalación

1. **Clonar el repositorio**

```bash
git clone https://github.com/tu-usuario/movie-insights-dashboard.git
cd movie-insights-dashboard
