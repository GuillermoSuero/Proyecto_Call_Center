from src.extraction import cargar_fuentes
from src.transformation import ejecutar_transformaciones
from src.load import procesar_carga

def main():
    print("Iniciando pipeline...")
    
    ruta_interacciones = 'data/raw/Data_Robust_Call_Center_Log_Interacciones.xlsx'
    ruta_maestro = 'data/raw/Data_Robust_Call_Center_Maestro_Clientes.xlsx'
    ruta_salida_consolidado = 'data/processed/Llamadas_Consolidadas.csv'
    ruta_salida_marcacion = 'data/processed/Base_Marcacion_Proactiva.csv'
    
    # Flujo secuencial
    df_int, df_cli = cargar_fuentes(ruta_interacciones, ruta_maestro)
    df_cons = ejecutar_transformaciones(df_int, df_cli)
    procesar_carga(df_cons, ruta_salida_consolidado, ruta_salida_marcacion)
    
    print("Pipeline finalizado exitosamente.")

if __name__ == "__main__":
    main()