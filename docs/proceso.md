# Proceso de calidad de datos y contacto de clientes

[← Volver al README](../README.md)

| Ficha del proceso |  |
| :--- | :--- |
| **Objetivo** | Entregar datos de llamadas confiables y una lista de clientes prioritarios para contactar. |
| **Alcance** | Empieza con la exportación de los archivos. Termina con la llamada al cliente. |
| **Frecuencia** | A demanda |
| **Entradas** | Registro de llamadas y maestro de clientes, en Excel |
| **Salidas** | `Llamadas_Consolidadas.csv` y `Base_Marcacion_Proactiva.csv` |
| **Estado** | Los pasos del pipeline están implementados. El análisis se hace en el cuaderno; la revisión de teléfonos y la llamada son manuales. |

## Diagrama

<p align="center">
  <img src="../assets/diagrama_proceso.svg" alt="Proceso de calidad de datos y contacto de clientes" width="100%">
</p>

El diagrama se lee de arriba hacia abajo. Cada columna es un responsable y cada franja horizontal, una fase.

## Responsables

| Responsable | Función |
| :--- | :--- |
| Operaciones | Exporta los archivos y completa los que falten |
| Pipeline ETL | Limpia, une, clasifica y exporta |
| Analista de datos | Calcula indicadores y corrige teléfonos |
| Equipo de campañas | Llama a los clientes de la lista |

## Actividades

| N.° | Actividad | Responsable | Detalle | Documento o sistema |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Exportar llamadas y clientes | Operaciones | Exportar las llamadas y los clientes a `data/raw/` | 2 Excel |
| 2 | Verificar los archivos de entrada | Pipeline ETL | Buscar los dos archivos en la carpeta | — |
| 3 | ¿Están los dos archivos? | Pipeline ETL | Comprobar que existan ambos | — |
| 4 | Completar el archivo faltante | Operaciones | Agregar el archivo que falta y volver al paso 1 | — |
| 5 | Corregir falsos abandonos y limpiar teléfonos | Pipeline ETL | Poner en cero los abandonos y dejar solo dígitos en los teléfonos | — |
| 6 | Unir llamadas con clientes | Pipeline ETL | Unir ambas tablas por `Customer_ID` | — |
| 7 | Clasificar contactos y complejidad | Pipeline ETL | Numerar los contactos y asignar la complejidad | — |
| 8 | Exportar consolidado y lista de marcación | Pipeline ETL | Guardar el consolidado y la lista Premium y Gold con campaña activa | 2 CSV |
| 9 | Calcular indicadores por cola | Analista de datos | Calcular AHT y tasa de abandono por cola | Cuaderno |
| 10 | Recibir la lista de marcación | Equipo de campañas | Tomar la lista de clientes por llamar | CSV |
| 11 | ¿Teléfono válido? | Equipo de campañas | Buscar la marca `REVISAR_TELEFONO` | — |
| 12 | Revisar y corregir el teléfono | Analista de datos | Corregir el número con otra fuente | — |
| 13 | Llamar al cliente | Equipo de campañas | Realizar la llamada de seguimiento | — |

## Decisiones

| Decisión | Si la respuesta es sí | Si la respuesta es no |
| :--- | :--- | :--- |
| 3. ¿Están los dos archivos? | Continúa en el paso 5 | Operaciones completa, paso 4 |
| 11. ¿Teléfono válido? | Se llama al cliente, paso 13 | El analista lo revisa, paso 12 |

## Excepciones

| Situación | Tratamiento |
| :--- | :--- |
| Falta un archivo | El proceso se detiene con un mensaje de error |
| El consolidado queda vacío | No se exporta ningún archivo |
| Un cliente aparece varias veces | Se conserva un solo registro en la lista de marcación |

## Indicadores del proceso

| Indicador | Cómo se calcula |
| :--- | :--- |
| Tiempo medio de atención (AHT) | Suma de segundos de llamadas atendidas ÷ llamadas atendidas |
| Tasa de abandono | Llamadas abandonadas ÷ total de llamadas |
| Reincidencia | Clientes con más de una llamada ÷ total de clientes |
| Complejidad | Alta si la llamada atendida supera los 180 segundos; baja en caso contrario |
