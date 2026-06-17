import os
import pandas as pd

def cargar_fuentes(ruta_interacciones_raw, ruta_maestro_raw):
    """Fase 1: Valida infraestructura y lee las fuentes de Excel."""
    if not os.path.exists(ruta_interacciones_raw) or not os.path.exists(ruta_maestro_raw):
        raise FileNotFoundError("Error critico: Faltan archivos XLSX en la ruta data/raw/")
        
    df_interacciones = pd.read_excel(ruta_interacciones_raw, engine='openpyxl')
    df_clientes = pd.read_excel(ruta_maestro_raw, engine='openpyxl')
    
    # Normalizacion Snake_Case
    df_interacciones.columns = [str(c).strip().replace(' ', '_') for c in df_interacciones.columns]
    df_clientes.columns = [str(c).strip().replace(' ', '_') for c in df_clientes.columns]
    
    return df_interacciones, df_clientes