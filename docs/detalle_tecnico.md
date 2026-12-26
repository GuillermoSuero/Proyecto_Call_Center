# Detalle técnico

[← Volver al README](../README.md)

Describe las columnas de los archivos y las reglas que aplica cada etapa.

## Diccionario de Datos

### 1. Tabla: Log_Interacciones (Métricas de Telefonía)
Registra el rastro transaccional e histórico de cada llamada entrante y saliente. Ubicado en formato Excel.

* **Interaction_ID (String):** Identificador único de la llamada (Llave Primaria). Permite la auditoría individual de los contactos.
* **Customer_ID (String):** Código de identificación único del cliente (Llave Foránea). Conecta la llamada con los datos comerciales.
* **Call_Date (Date):** Fecha de ejecución de la llamada. Esencial para análisis de series de tiempo y particionamiento físico de la data.
* **Duration_Seconds (Integer):** Tiempo de conversación neto en segundos. Base analítica para el cálculo de la eficiencia de los asesores.
* **Status (String):** Estado final de la interacción. Valores permitidos: `Answered` (Conversación establecida) o `Abandoned` (El cliente finalizó la llamada en cola de espera).
* **Queue (String):** Línea de negocio asignada a la llamada (Ventas, Soporte, Retenciones, Reclamos).

### 2. Tabla: Maestro_Clientes (Perfil Comercial - CRM)
Contiene la información demográfica y la estrategia comercial del cliente. Ubicado en formato Excel.

* **Customer_ID (String):** Identificador único del cliente (Llave Primaria). Garantiza unicidad en la capa dimensional.
* **Customer_Name (String):** Nombre completo del usuario Seguro/Banca.
* **Segment (String):** Clasificación de valor comercial del cliente (Premium, Gold, Regular). Define la prioridad en las reglas de ruteo.
* **Phone_Number (String):** Teléfono registrado. Objetivo principal del proceso de sanitización para las campañas de salida.
* **Has_Active_Campaign (String):** Flag comercial (SI / NO) que denota si el cliente cuenta con una oferta disponible para venta cruzada.

## Arquitectura del Pipeline (Procesamiento ETL)

* **Extracción (Extract):** Validación de rutas mediante el sistema operativo y lectura optimizada de hojas de cálculo Excel (`.xlsx`) forzando la normalización de cabeceras en formato `Snake_Case` para eliminar espacios en blanco.
* **Transformación (Transform):**
  * **Limpieza:** Regla de negocio que fuerza `Duration_Seconds = 0` cuando `Status = 'Abandoned'`.
  * **Estandarización:** Uso de expresiones regulares para limpiar campos de contacto mal digitados y mapeo de excepciones con la etiqueta `REVISAR_TELEFONO`.
  * **Analítica Avanzada:** Identificación de reincidencias de contacto y problemas crónicos no resueltos.
  * **Clasificación:** Segmentación analítica por nivel de complejidad operativa.
* **Carga (Load):** Exportación automatizada de reportes limpios y unificados hacia el directorio de datos procesados.

## Salidas

- **`Llamadas_Consolidadas.csv`**: una fila por llamada, con los datos del cliente y las columnas calculadas.
- **`Base_Marcacion_Proactiva.csv`**: un registro por cliente Premium o Gold con campaña activa.

| Columna calculada | Regla |
| :--- | :--- |
| `Phone_Number_Clean` | Solo dígitos; `REVISAR_TELEFONO` si tiene menos de 7 |
| `Interaction_Sequence` | Número de orden de la llamada de cada cliente, por fecha |
| `Operational_Complexity` | `Nula` si fue abandonada, `Baja` hasta 180 segundos, `Alta` si los supera |
