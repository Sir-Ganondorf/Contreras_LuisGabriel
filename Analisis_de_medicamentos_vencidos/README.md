# Análisis de medicamentos vencidos en Colombia (Datos Abiertos)

**Autor:** Luis Gabriel Contreras  
**Fecha de descarga del dataset:** 2025-12-16  
**Fuente:** Datos Abiertos Colombia  
**URL (sin acortar):** https://www.datos.gov.co/resource/vwwf-4ftk.json  

## Descripción del proyecto
Este proyecto analiza registros del conjunto **CÓDIGO ÚNICO DE MEDICAMENTOS VENCIDOS (vwwf-4ftk)** de Datos Abiertos Colombia, consumido en formato **JSON**. El objetivo es **caracterizar** los medicamentos vencidos (tendencias temporales, categorías más frecuentes y patrones por variables farmacéuticas) para apoyar la gestión y el control sanitario.

## Preguntas de investigación
1. ¿En qué **años** se concentran más registros según `fechavencimiento`?
2. ¿Qué **titulares**, **productos** y **principios activos** aparecen con mayor frecuencia?
3. ¿Qué **vías de administración** y **formas farmacéuticas** predominan en los registros vencidos?
4. ¿Qué relaciones (correlaciones) aparecen entre variables numéricas disponibles (p. ej. `cantidad`, `cantidadcum`)?

## Origen de los datos (obligatorio)
- **Nombre del conjunto de datos:** CÓDIGO ÚNICO DE MEDICAMENTOS VENCIDOS (vwwf-4ftk)  
- **Plataforma:** Datos Abiertos Colombia  
- **URL:** https://www.datos.gov.co/resource/vwwf-4ftk.json  
- **Fecha de descarga:** 2025-12-16  
- **Descripción:** Dataset en formato JSON con información de registros de medicamentos vencidos. Incluye variables como `producto`, `titular`, `registrosanitario`, fechas (`fechaexpedicion`, `fechavencimiento`, etc.), clasificación ATC (`atc`, `descripcionatc`), `viaadministracion`, `principioactivo`, `formafarmaceutica`, y campos CUM (`expedientecum`, `consecutivocum`, `cantidadcum`).

## Metodología
### 1) Carga de datos (Pandas)
- Consumo del JSON vía `requests + pandas` (Socrata).
- Guardado del dataset **sin modificar** en `data/raw/` en formato **CSV**.

### 2) Limpieza (Pandas + NumPy)
Incluye:
- Manejo de valores nulos (por ejemplo, eliminar registros sin `fechavencimiento`).
- Identificación y marcado de atípicos (IQR) para variables numéricas (si aplica).
- Conversión de tipos: fechas a `datetime`, variables numéricas a `float/int`, estandarización de texto.
- Filtrado farmacéutico básico: consistencia de cantidades (no negativas) y creación de variables derivadas (`dias_desde_vencimiento`, `anio_venc`, `mes_venc`).

### 3) Análisis estadístico (obligatorio)
Incluye:
- Tendencia central: media, mediana, moda (en variables numéricas disponibles).
- Dispersión: varianza, desviación estándar, rango.
- Tablas de frecuencias.
- Porcentajes y proporciones.
- Correlaciones entre variables numéricas disponibles.

### 4) Visualizaciones (Matplotlib + Seaborn)
Incluye como mínimo:
- Histograma
- Boxplot
- Gráfico de barras
- Heatmap de correlaciones
- Línea de tiempo (serie temporal por `fechavencimiento`)
- Comparativos por categorías (p. ej. `viaadministracion`, `formafarmaceutica`, `estadoregistro`)

> Cada gráfico incluye título, ejes rotulados y leyenda (si aplica).

## Resultados y hallazgos principales
- El dataset contiene únicamente registros vencidos: **153,298** (100% con `vencido = True`).  
  Esto implica que el análisis es **descriptivo** (no comparativo contra “no vencidos” dentro del mismo conjunto).
- El **año pico** de vencimiento es **2016**, con **19,280** registros.
- El **titular** con más registros es **PFIZER S.A.S.**, con **8,426** registros.
- El **principio activo** más frecuente es **IBUPROFENO**, con **1,955** registros.
- La **vía de administración** predominante es **ORAL**, con **102,196** registros.

## Conclusiones, limitaciones y recomendaciones
**Conclusiones**
- La distribución temporal permite identificar periodos con mayor concentración de vencimientos (pico en 2016), útiles para focalizar auditorías o campañas de control.
- Predomina la vía ORAL, lo que sugiere alta presencia de presentaciones de uso común (tabletas/cápsulas), relevante para estrategias de disposición segura.

**Limitaciones**
- El conjunto ya está filtrado a **medicamentos vencidos**, por lo que no permite análisis comparativos con medicamentos vigentes en el mismo dataset.
- Puede existir sesgo por subregistro o cambios en reportes a lo largo del tiempo.

**Recomendaciones / trabajo futuro**
- Complementar con datasets de medicamentos vigentes o registros sanitarios activos para comparar patrones.
- Profundizar en análisis por categorías ATC y por forma farmacéutica para priorizar grupos terapéuticos.

## Estructura del repositorio
```
Contreras_LuisGabriel/Analisis_de_medicamentos_vencidos/
├── README.md
├── data/
│   ├── raw/              # datos descargados sin modificar (CSV)
│   └── processed/        # dataset limpio (CSV)
├── notebooks/
│   ├── 01-exploracion.ipynb
│   ├── 02-limpieza.ipynb
│   └── 03-analisis-visualizaciones.ipynb
├── src/
│   ├── limpieza.py
│   ├── analisis.py
│   └── visualizaciones.py
└── Screenshot/           # opcional
```

## Cómo ejecutar
1. Crear entorno e instalar dependencias (en Git Bash o terminal de VS Code):
   ```bash
   python -m venv .venv
   source .venv/Scripts/activate
   pip install -r requirements.txt
   ```
2. Ejecutar notebooks en orden:
   ```bash
   jupyter lab
   ```
