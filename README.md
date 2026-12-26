<p align="center">
  <img src="assets/portada.jpg" alt="Asesora con audífonos atendiendo una llamada en un call center" width="100%">
</p>

<h1 align="center">ETL de Calidad para Call Center</h1>
<p align="center">Limpia el registro de llamadas, lo cruza con los clientes y arma la lista de a quién volver a llamar</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python: 3.x">
  <img src="https://img.shields.io/badge/pandas-2.2-150458?logo=pandas&logoColor=white" alt="pandas: 2.2">
  <img src="https://img.shields.io/badge/Excel-openpyxl-217346" alt="Excel: openpyxl">
  <img src="https://img.shields.io/badge/estado-funcional-16A34A" alt="estado: funcional">
</p>

| Ficha |  |
| :--- | :--- |
| **Sector** | Seguros y banca · atención al cliente |
| **Usuarios** | Supervisores y equipo de campañas |
| **Entrada** | 2 archivos Excel: llamadas y clientes |
| **Salida** | 2 archivos CSV: llamadas consolidadas y base de marcación |
| **Estado** | Funciona de principio a fin con datos de referencia |

## Contenido

[Resumen](#resumen) · [Problema de negocio](#problema-de-negocio) · [Cómo funciona](#cómo-funciona) · [Arquitectura](#arquitectura) · [Modelo de datos](#modelo-de-datos) · [Indicadores](#indicadores) · [Tecnologías](#tecnologías) · [Estructura](#estructura-del-repositorio) · [Uso](#instalación-y-uso) · [Estado](#estado-del-proyecto) · [Datos](#datos-de-referencia) · [Documentación](#documentación) · [Autor](#autor)

## Resumen

Este proyecto toma el registro de llamadas de un call center, corrige sus errores y lo une con los datos comerciales de cada cliente. Entrega una tabla lista para calcular indicadores y una lista de clientes Premium y Gold con campaña activa para llamar.

Con los datos de referencia incluidos procesa 100 llamadas de 48 clientes, corrige 4 falsos abandonos y deja 11 clientes en la lista de marcación.

## Problema de negocio

Un registro con errores distorsiona los indicadores y hace perder llamadas. Hay abandonos con minutos de conversación, teléfonos mal escritos y datos comerciales en otro archivo.

| Pregunta | Cómo la responde |
| :--- | :--- |
| ¿Las llamadas abandonadas están bien registradas? | Pone su duración en cero |
| ¿El teléfono sirve para llamar? | Deja solo dígitos y marca los que tienen menos de 7 |
| ¿El cliente ya había llamado antes? | Numera sus llamadas por fecha |
| ¿A quién conviene llamar primero? | Filtra Premium y Gold con campaña activa, sin repetir clientes |

## Cómo funciona

<p align="center">
  <img src="assets/diagrama_como_funciona.svg" alt="Cómo funciona: ETL de Calidad para Call Center" width="100%">
</p>

## Arquitectura

Cada etapa está en su propio archivo dentro de `src/` y `main.py` las ejecuta en orden.

<p align="center">
  <img src="assets/diagrama_arquitectura.svg" alt="Arquitectura: ETL de Calidad para Call Center" width="100%">
</p>

## Modelo de datos

El significado de cada columna está en el [detalle técnico](docs/detalle_tecnico.md).

<p align="center">
  <img src="assets/diagrama_modelo_datos.svg" alt="Modelo de datos: ETL de Calidad para Call Center" width="100%">
</p>

## Indicadores

| Indicador | Cómo se calcula |
| :--- | :--- |
| **Tiempo medio de atención (AHT)** | Suma de segundos de llamadas atendidas ÷ llamadas atendidas |
| **Tasa de abandono** | Llamadas abandonadas ÷ total de llamadas |
| **Reincidencia** | Clientes con más de una llamada ÷ total de clientes |
| **Complejidad** | Alta si la llamada atendida supera los 180 segundos; baja en caso contrario |

El cálculo por cola de atención se explora en [`notebooks/sandbox_etl.ipynb`](notebooks/sandbox_etl.ipynb).

## Tecnologías

| Tecnología | Para qué se usa | Estado |
| :--- | :--- | :--- |
| **Python** | Ejecutar el proceso completo | En uso |
| **pandas** | Limpiar, unir y filtrar las tablas | En uso |
| **Regex (re)** | Quitar de los teléfonos lo que no sea un dígito | En uso |
| **openpyxl** | Leer los archivos de Excel | En uso |
| **Jupyter** | Probar las reglas antes de llevarlas al código | En uso |
| **Power BI** | Mostrar los indicadores a los supervisores | Previsto |

## Estructura del repositorio

```text
etl-calidad-call-center/
├── main.py        # Ejecuta el proceso completo
├── src/           # Extracción, transformación y carga
├── data/
│   ├── raw/       # Archivos de Excel de entrada
│   └── processed/ # Archivos CSV de salida
├── notebooks/     # Exploración paso a paso
├── logs/          # Registro de errores
├── docs/          # Detalle técnico
└── assets/        # Imágenes y diagramas
```

## Instalación y uso

```bash
git clone https://github.com/GuillermoSuero/etl-calidad-call-center.git
cd etl-calidad-call-center

pip install -r requirements.txt
python main.py
```

Los resultados quedan en `data/processed/`.

## Estado del proyecto

- [x] Extracción, limpieza, cruce y exportación
- [x] Exploración de indicadores en el cuaderno
- [ ] Pruebas automáticas
- [ ] Tablero en Power BI

## Datos de referencia

Los nombres, teléfonos y llamadas son referenciales. No se incluyen datos reales ni información confidencial de ninguna empresa.

La foto de portada fue generada con IA y es solo ilustrativa.

## Documentación

- **[Detalle técnico](docs/detalle_tecnico.md)**: columnas, reglas de limpieza y etapas del proceso

## Autor

**Guillermo Suero** · Data Analyst y Data Engineer Jr.

[LinkedIn](https://www.linkedin.com/in/guisu2001/) · [GitHub](https://github.com/GuillermoSuero) · [guisudelacruz01@gmail.com](mailto:guisudelacruz01@gmail.com)
