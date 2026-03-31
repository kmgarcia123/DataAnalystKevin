# 🛒 Dashboard de Ventas Retail

Análisis completo de un dataset de ventas retail usando **Python** para la limpieza y exploración de datos, y **Power BI** para la visualización ejecutiva interactiva.

---

## 🎯 Objetivo

Identificar patrones de compra, segmentos de clientes y tendencias de ventas para apoyar decisiones estratégicas de negocio.

---

## 🔗 Links del Proyecto

| Recurso | Link |
|---|---|
| 📊 Dashboard interactivo | [Ver en Power BI](https://app.powerbi.com/view?r=eyJrIjoiZDhhMTk2YzMtY2NkNi00MDM5LTk5OTktMmNlN2M5NDA2MGMwIiwidCI6Ijc0YzBjMjUwLTFjNzctNDA1ZC05YjFlLTlhYzFmNTA4YWJlMyIsImMiOjR9) |
| 🐍 Código Python | [analisis.py](./analisis.py) |
| 📂 Dataset original | [retail_sales_dataset.csv](./data/retail_sales_dataset.csv) |

---

## 📊 Vista previa del Dashboard

![Dashboard de Ventas](./preview.jpeg)

---

## 📈 Resultados Principales

| KPI | Valor |
|---|---|
| 💰 Total Ventas | $456K |
| 👥 Total Clientes | 1,000 |
| 🧾 Ticket Promedio | $456 |
| 📦 Total Transacciones | 1,000 |

### Insights encontrados
- **Electronics** y **Clothing** lideran en ventas con ~$155K cada uno
- El segmento **46-55 años** es el mayor comprador por grupo de edad
- Ventas equilibradas entre géneros: 51.1% Female · 48.9% Male
- Pico de ventas en el mes de **Mayo**

---

## 🛠️ Herramientas Utilizadas

| Herramienta | Uso |
|---|---|
| Python (Pandas) | Limpieza y transformación de datos |
| Python (Matplotlib) | Análisis exploratorio visual |
| Power BI | Dashboard ejecutivo interactivo |
| CSV | Almacenamiento y transferencia de datos |

---

## 📁 Estructura del Proyecto

```
dashboard-ventas/
├── data/
│   ├── retail_sales_dataset.csv   ← dataset original
│   ├── ventas_limpias.csv         ← datos procesados
│   ├── resumen_categoria.csv      ← análisis por categoría
│   ├── tendencia_mensual.csv      ← tendencia de ventas
│   └── resumen_genero.csv         ← análisis por género
├── analisis.py                    ← script de análisis Python
├── dashboard.pbix                 ← archivo Power BI
├── preview.jpeg                   ← captura del dashboard
└── README.md                      ← este archivo
```

---

## 🚀 Cómo reproducir el análisis

```bash
# 1. Clona el repositorio
git clone https://github.com/kmgarcia123/DataAnalystKevin.git

# 2. Entra a la carpeta del proyecto
cd DataAnalystKevin/dashboard-ventas

# 3. Instala las dependencias
pip install pandas matplotlib

# 4. Ejecuta el análisis
python analisis.py
```

---

**Kevin Mauricio García Angulo** · [Portafolio](https://kmgarcia123.github.io/DataAnalystKevin) · [LinkedIn](https://linkedin.com/in/tu-perfil)
