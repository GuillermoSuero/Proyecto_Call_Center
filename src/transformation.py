import pandas as pd
import re

def ejecutar_transformaciones(df_interacciones_raw, df_clientes_raw):
    df_interacciones = df_interacciones_raw.copy()
    df_clientes = df_clientes_raw.copy()
    
    # Limpieza de Falsos Abandonos
    df_interacciones.loc[df_interacciones['Status'] == 'Abandoned', 'Duration_Seconds'] = 0
    df_clientes['Phone_Number'] = df_clientes['Phone_Number'].astype(str).str.strip()
    
    def aplicar_regex_telefono(telefono_raw):
        telefono_limpio = re.sub(r'\D', '', telefono_raw)
        if len(telefono_limpio) < 7:
            return "REVISAR_TELEFONO"
        return telefono_limpio
        
    df_clientes['Phone_Number_Clean'] = df_clientes['Phone_Number'].apply(aplicar_regex_telefono)
    df_consolidado = pd.merge(df_interacciones, df_clientes, on='Customer_ID', how='left')
    
    df_consolidado['Call_Date'] = pd.to_datetime(df_consolidado['Call_Date'])
    df_consolidado['Duration_Seconds'] = df_consolidado['Duration_Seconds'].astype('int64')
    
    df_consolidado = df_consolidado.sort_values(by=['Customer_ID', 'Call_Date']).reset_index(drop=True)
    df_consolidado['Interaction_Sequence'] = df_consolidado.groupby('Customer_ID').cumcount() + 1
    
    df_consolidado['Operational_Complexity'] = 'Baja'
    df_consolidado.loc[df_consolidado['Status'] == 'Abandoned', 'Operational_Complexity'] = 'Nula'
    df_consolidado.loc[(df_consolidado['Status'] == 'Answered') & (df_consolidado['Duration_Seconds'] <= 180), 'Operational_Complexity'] = 'Baja'
    df_consolidado.loc[(df_consolidado['Status'] == 'Answered') & (df_consolidado['Duration_Seconds'] > 180), 'Operational_Complexity'] = 'Alta'
    
    return df_consolidado