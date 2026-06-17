import pandas as pd

def procesar_carga(df_consolidado, ruta_salida_consolidado, ruta_salida_marcacion):
    if df_consolidado.empty:
        raise ValueError("El DataFrame consolidado esta vacio.")
        
    df_base_marcacion = df_consolidado[
        (df_consolidado['Segment'].isin(['Premium', 'Gold'])) & 
        (df_consolidado['Has_Active_Campaign'] == 'SI')
    ].copy().drop_duplicates(subset=['Customer_ID'])
    
    df_consolidado.to_csv(ruta_salida_consolidado, index=False, encoding='utf-8')
    df_base_marcacion.to_csv(ruta_salida_marcacion, index=False, encoding='utf-8')