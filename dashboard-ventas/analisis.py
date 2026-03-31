import pandas as pd
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

# ── 1. CARGAR DATOS ──────────────────────────────────────────────
df = pd.read_csv('data/retail_sales_dataset.csv', encoding='latin-1')
print("✓ Datos cargados:", df.shape)
print(df.head())

# ── 2. LIMPIEZA ──────────────────────────────────────────────────
print("\n📋 Valores nulos por columna:")
print(df.isnull().sum())

# Convertir fecha
df['Date'] = pd.to_datetime(df['Date'])

# Columnas nuevas útiles
df['Year']       = df['Date'].dt.year
df['Month']      = df['Date'].dt.month
df['Month_Name'] = df['Date'].dt.strftime('%B')

print("\n✓ Limpieza completada.")

# ── 3. KPIs PRINCIPALES ──────────────────────────────────────────
print("\n" + "="*50)
print("📊 KPIs PRINCIPALES")
print("="*50)
print(f"  Total Ventas:      ${df['Total Amount'].sum():,.0f}")
print(f"  Total Transacc.:   {df['Transaction ID'].nunique():,}")
print(f"  Total Clientes:    {df['Customer ID'].nunique():,}")
print(f"  Ticket Promedio:   ${df['Total Amount'].mean():,.1f}")
print(f"  Cantidad vendida:  {df['Quantity'].sum():,} unidades")

# ── 4. ANÁLISIS POR CATEGORÍA ────────────────────────────────────
print("\n📦 Ventas por Categoría de Producto:")
categoria = df.groupby('Product Category').agg(
    Ventas=('Total Amount', 'sum'),
    Transacciones=('Transaction ID', 'count'),
    Cantidad=('Quantity', 'sum'),
    Ticket_Prom=('Total Amount', 'mean')
).round(2)
print(categoria)

# ── 5. ANÁLISIS POR GÉNERO ───────────────────────────────────────
print("\n👥 Ventas por Género:")
genero = df.groupby('Gender').agg(
    Ventas=('Total Amount', 'sum'),
    Clientes=('Customer ID', 'nunique')
).round(2)
print(genero)

# ── 6. ANÁLISIS POR EDAD ─────────────────────────────────────────
df['Age Group'] = pd.cut(df['Age'],
    bins=[0, 25, 35, 45, 55, 100],
    labels=['18-25', '26-35', '36-45', '46-55', '55+'])

print("\n🎂 Ventas por Grupo de Edad:")
edad = df.groupby('Age Group', observed=True)['Total Amount'].sum().round(2)
print(edad)

# ── 7. TENDENCIA MENSUAL ─────────────────────────────────────────
tendencia = df.groupby(['Year', 'Month']).agg(
    Ventas=('Total Amount', 'sum'),
    Transacciones=('Transaction ID', 'count')
).reset_index()

# ── 8. EXPORTAR PARA POWER BI ────────────────────────────────────
df.to_csv('data/ventas_limpias.csv', index=False)
categoria.reset_index().to_csv('data/resumen_categoria.csv', index=False)
tendencia.to_csv('data/tendencia_mensual.csv', index=False)
genero.reset_index().to_csv('data/resumen_genero.csv', index=False)

print("\n✅ Archivos exportados para Power BI:")
print("   → data/ventas_limpias.csv")
print("   → data/resumen_categoria.csv")
print("   → data/tendencia_mensual.csv")
print("   → data/resumen_genero.csv")

# ── 9. GRÁFICOS DE EXPLORACIÓN ───────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(14, 9))
fig.suptitle('Análisis Exploratorio — Dashboard de Ventas Kevin García', fontsize=14, fontweight='bold')

# Ventas por categoría
resumen_cat = categoria.reset_index()
axes[0,0].bar(resumen_cat['Product Category'], resumen_cat['Ventas'],
              color=['#0B3D91','#1A73E8','#7BAFD4'])
axes[0,0].set_title('Ventas Totales por Categoría')
axes[0,0].set_ylabel('USD')

# Transacciones por categoría
axes[0,1].bar(resumen_cat['Product Category'], resumen_cat['Transacciones'],
              color=['#C9A84C','#E2C07A','#F5DFA0'])
axes[0,1].set_title('Transacciones por Categoría')
axes[0,1].set_ylabel('# Transacciones')

# Tendencia mensual
tendencia_mes = df.groupby('Month')['Total Amount'].sum().reset_index()
axes[1,0].plot(tendencia_mes['Month'], tendencia_mes['Total Amount'],
               marker='o', color='#0B3D91', linewidth=2, markersize=6)
axes[1,0].set_title('Tendencia Mensual de Ventas')
axes[1,0].set_xlabel('Mes')
axes[1,0].set_ylabel('USD')
axes[1,0].set_xticks(range(1,13))
axes[1,0].set_xticklabels(['Ene','Feb','Mar','Abr','May','Jun',
                            'Jul','Ago','Sep','Oct','Nov','Dic'])

# Ventas por género
axes[1,1].pie(genero['Ventas'], labels=genero.index,
              autopct='%1.1f%%', colors=['#0B3D91','#C9A84C'])
axes[1,1].set_title('Ventas por Género')

plt.tight_layout()
plt.savefig('data/exploracion.png', dpi=150, bbox_inches='tight')
plt.show()
print("\n✓ Gráfico guardado en data/exploracion.png")