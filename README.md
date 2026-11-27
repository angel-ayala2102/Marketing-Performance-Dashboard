# Marketing Performance Dashboard | Power BI

[Español](#español) | [English](#english)

![Marketing Performance Dashboard — Executive Overview](dashboard_preview.png)

---

## Español

Dashboard interactivo de inteligencia de negocios diseñado para monitorear el rendimiento del marketing digital, comparar canales publicitarios y evaluar la eficiencia de las campañas mediante datos sintéticos.

**Herramientas:** Power BI Desktop · DAX · Power Query · Python (generación de datos sintéticos)

### Objetivo de negocio

El dashboard reúne las métricas de marketing en una vista ejecutiva para ayudar a analistas y equipos de marketing a responder preguntas como:

- ¿Qué canales generan más impresiones y conversiones?
- ¿Con qué eficiencia se utiliza el presupuesto publicitario?
- ¿Qué campañas y fuentes de datos presentan una mayor interacción?
- ¿Cómo evoluciona el rendimiento de los canales a lo largo del tiempo?

### Conjunto de datos

El conjunto de datos contiene **4,015 registros diarios a nivel de campaña**, correspondientes al periodo del 1 de enero al 31 de diciembre de 2023, distribuidos entre cuatro canales de marketing, nueve fuentes de datos y once campañas. Todos los datos de rendimiento son sintéticos; los nombres de las plataformas son ilustrativos y no representan datos reales de clientes ni de las plataformas.

Un script de Python generado con asistencia de IA simula el rendimiento de las campañas mediante una semilla aleatoria fija, modelos de costos específicos por canal, patrones estacionales, efectos del día de la semana y variaciones diarias. El CSV contiene diez campos, entre ellos fechas, identificadores de campaña, impresiones, clics, gasto publicitario, visualizaciones de video, conversiones e ingresos.

### Funcionalidades del dashboard

- **KPIs ejecutivos:** ocho tarjetas de resumen con minigráficas de tendencia (sparklines).
- **Filtros interactivos:** fuente de datos, canal, campaña, conjunto de anuncios (ad set) y rango de fechas.
- **Análisis de series temporales:** impresiones mensuales por canal de marketing.
- **Desglose del rendimiento:** tablas por canal, fuente de datos y campaña, con formato condicional e indicadores comparativos de impresiones y CTR.
- **Modelado de datos:** datos de marketing y una tabla calendario, con medidas DAX para calcular KPIs y comparar el rendimiento.

### Indicadores clave de rendimiento

Los siguientes valores corresponden al año simulado completo, tal como se muestran en el dashboard.

| KPI | Valor | Definición |
| --- | ---: | --- |
| Spend (gasto) | $1.02M | Gasto publicitario total (USD) |
| CPM | $15.54 | Costo por cada 1,000 impresiones pagadas |
| CTR | 1.89% | Clics divididos entre impresiones |
| CPC | $0.92 | Gasto dividido entre clics pagados |
| Video Views | 17M | Total de visualizaciones de video |
| Impressions | 70M | Total de impresiones |
| Conversions | 64K | Total de conversiones |
| Conversion Rate | 4.83% | Conversiones divididas entre clics |

### Hallazgos principales

- **Programmatic lidera en alcance:** aproximadamente 35.1 millones de impresiones, equivalentes a la mitad del total, pero con un CTR de 0.78%. Esto ilustra la diferencia entre alcance e interacción.
- **Paid Search destaca en interacción y conversiones:** un CTR de 5.91% y 31,104 conversiones, aproximadamente el 49% de las conversiones totales de todos los canales.
- **Paid Social presenta un pico a mitad de año:** las impresiones mensuales alcanzan aproximadamente 2.46 millones en julio antes de disminuir en septiembre, lo que refleja la estacionalidad incorporada en los datos sintéticos.

Estos hallazgos demuestran cómo el dashboard puede apoyar las comparaciones entre canales y la toma de decisiones de marketing. Describen un comportamiento simulado, no resultados comerciales reales ni evidencia de efectividad de campañas reales.

### Contenido del repositorio

| Archivo | Descripción |
| --- | --- |
| `Marketing_Performance_Dashboard.pbix` | Reporte interactivo de Power BI y modelo de datos |
| `marketing_data.csv` | Conjunto de datos sintéticos de marketing |
| `generate_synthetic_data.py` | Script de generación de datos en Python con asistencia de IA |
| `dashboard_preview.png` | Captura de la vista ejecutiva |
| `README.md` | Documentación del proyecto |

### Cómo utilizar el dashboard

1. Descarga o clona el repositorio y conserva los archivos en la misma carpeta.
2. Abre `Marketing_Performance_Dashboard.pbix` en Power BI Desktop.
3. Explora el dashboard mediante los filtros disponibles. El reporte contiene datos importados, por lo que puedes explorar las visualizaciones sin actualizar el CSV.
4. Para actualizar los datos, ve a **Home → Transform data → Data source settings**, selecciona el origen CSV, elige **Change Source** y localiza tu copia de `marketing_data.csv`. Confirma el cambio, actualiza el reporte y guarda.

Si deseas regenerar los datos, ejecuta el siguiente comando desde la carpeta del proyecto (Python 3; no requiere paquetes de terceros). El comando sobrescribe el archivo `marketing_data.csv` existente con datos sintéticos reproducibles.

```bash
python generate_synthetic_data.py
```

### Origen del proyecto y contribución

Este proyecto surgió de un [ejercicio de recreación de dashboards de Technical Customer Success](https://github.com/ej29-r3d/Marketing-Analytics-Assignments/tree/main/tcs-assignment) de acceso público. La versión para el portafolio adapta la distribución de referencia con un estilo visual personalizado y elimina la identidad corporativa original. Es un ejercicio independiente de portafolio, no un dashboard oficial de la empresa ni un proyecto para un cliente.

Mi contribución se centra en la implementación del reporte de Power BI, la configuración de su modelo de datos, medidas, filtros interactivos y visualizaciones, así como la adaptación de su presentación visual. Se utilizó asistencia de IA durante el desarrollo, incluida la generación del conjunto de datos sintéticos y su script de Python. Los materiales originales de referencia no se incluyen en este repositorio.

---

## English

An interactive business intelligence dashboard designed to monitor digital marketing performance, compare advertising channels, and evaluate campaign efficiency using synthetic data.

**Tools:** Power BI Desktop · DAX · Power Query · Python (synthetic data generation)

### Business objective

The dashboard brings marketing metrics into a single executive overview to help analysts and marketing teams answer questions such as:

- Which channels generate the most impressions and conversions?
- How efficiently is advertising budget being spent?
- Which campaigns and data sources have stronger engagement?
- How does channel performance evolve over time?

### Dataset

The dataset contains **4,015 daily campaign-level records** covering January 1 through December 31, 2023, across four marketing channels, nine data sources, and eleven campaigns. All performance data are synthetic; platform names are illustrative and do not represent actual customer or platform data.

A Python script generated with AI assistance simulates campaign performance using a fixed random seed, channel-specific cost models, seasonal patterns, weekday effects, and daily variation. The CSV contains ten fields, including dates, campaign identifiers, impressions, clicks, advertising spend, video views, conversions, and revenue.

### Dashboard features

- **Executive KPIs:** eight summary cards with sparklines.
- **Interactive filters:** data source, channel, campaign, ad set, and date range.
- **Time-series analysis:** monthly impressions by marketing channel.
- **Performance breakdowns:** tables at channel, data source, and campaign level with conditional formatting and comparison indicators for impressions and CTR.
- **Data modeling:** marketing data and a calendar table, with DAX measures for KPI calculations and performance comparisons.

### Key performance indicators

The following values represent the full simulated year, as displayed in the dashboard.

| KPI | Value | Definition |
| --- | ---: | --- |
| Spend | $1.02M | Total advertising spend (USD) |
| CPM | $15.54 | Spend per 1,000 paid impressions |
| CTR | 1.89% | Clicks divided by impressions |
| CPC | $0.92 | Spend divided by paid clicks |
| Video Views | 17M | Total video views |
| Impressions | 70M | Total impressions |
| Conversions | 64K | Total conversions |
| Conversion Rate | 4.83% | Conversions divided by clicks |

### Key findings

- **Programmatic drives reach:** approximately 35.1 million impressions, or half of all impressions, but with a CTR of 0.78%. This illustrates the distinction between reach and engagement.
- **Paid Search delivers strong engagement and conversions:** a CTR of 5.91% and 31,104 conversions, approximately 49% of total conversions across all channels.
- **Paid Social shows a midyear peak:** monthly impressions rise to approximately 2.46 million in July before declining in September, reflecting seasonality embedded in the synthetic dataset.

These findings demonstrate how the dashboard can support channel comparisons and marketing decisions. They describe simulated behavior, not actual commercial outcomes or evidence of real-world campaign effectiveness.

### Repository contents

| File | Description |
| --- | --- |
| `Marketing_Performance_Dashboard.pbix` | Interactive Power BI report and data model |
| `marketing_data.csv` | Synthetic marketing dataset |
| `generate_synthetic_data.py` | AI-assisted Python data generation script |
| `dashboard_preview.png` | Screenshot of the executive overview |
| `README.md` | Project documentation |

### How to use the dashboard

1. Download or clone the repository and keep the files in the same folder.
2. Open `Marketing_Performance_Dashboard.pbix` in Power BI Desktop.
3. Explore the dashboard using the available filters. The report contains imported data, so the existing visuals can be explored without refreshing the CSV.
4. To refresh the data, go to **Home → Transform data → Data source settings**, select the CSV source, choose **Change Source**, and browse to your local copy of `marketing_data.csv`. Confirm the change, refresh the report, and save.

To regenerate the dataset, optionally run the following command from the project folder (Python 3; no third-party packages required). It overwrites the existing `marketing_data.csv` with reproducible synthetic data.

```bash
python generate_synthetic_data.py
```

### Project background and contribution

This project originated from a publicly accessible [Technical Customer Success dashboard recreation challenge](https://github.com/ej29-r3d/Marketing-Analytics-Assignments/tree/main/tcs-assignment). The portfolio version adapts the reference layout with personalized visual styling and removes the original company branding. It is an independent portfolio exercise, not an official company dashboard or client engagement.

My contribution focuses on implementing the Power BI report, configuring its data model, measures, interactive filters and visualizations, and adapting its visual presentation. AI assistance was used during development, including generating the synthetic dataset and its Python script. The original reference materials are not included in this repository.

---

## Autor / Author

**Ángel Luis Ayala Guzmán** · Data Analytics & Business Intelligence Portfolio

[Portfolio](https://angel-ayala-portfolio.my.canva.site/) · [LinkedIn](https://www.linkedin.com/in/angel-luis-ayala) · [angelluisayala21@gmail.com](mailto:angelluisayala21@gmail.com)
