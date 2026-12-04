"""
Pipeline automatizado para el cálculo del Índice (SHI) y Brecha de Salud del Suelo (SHG).
Caso de estudio: Cuenca del Río Maipo (Ecosistema de Referencia Nativo vs. Viña Santa Rita).
"""

import numpy as np
import pandas as pd

# 1. Generación de datos sintéticos basados en el marco del proyecto de tesis
np.random.seed(42)
n_muestras = 30

# Ecosistema de Referencia Nativo (Genosoil - Línea Base)
ref_data = {
    'tratamiento': 'Referencia_Nativa',
    'db_g_cm3': np.random.normal(1.25, 0.05, n_muestras),      # Densidad aparente
    'tp_pct': np.random.normal(52.0, 2.0, n_muestras),        # Porosidad total
    'awc_pct': np.random.normal(18.0, 1.5, n_muestras),       # Capacidad agua aprovechable
    'ph': np.random.normal(6.8, 0.2, n_muestras),             # Reacción del suelo
    'ce_ds_m': np.random.normal(0.4, 0.08, n_muestras),       # Conductividad eléctrica
    'cos_pct': np.random.normal(3.5, 0.4, n_muestras),        # Carbono orgánico del suelo
    'caco3_pct': np.random.normal(1.2, 0.2, n_muestras),      # Carbonato de calcio
    'cbm_mg_kg': np.random.normal(320.0, 25.0, n_muestras)    # Carbono biomasa microbiana
}

# Sistema Agrícola Intervenido (Phenosoil - Vitícola)
agri_data = {
    'tratamiento': 'Agricola_Vinis',
    'db_g_cm3': np.random.normal(1.55, 0.08, n_muestras),
    'tp_pct': np.random.normal(41.0, 2.5, n_muestras),
    'awc_pct': np.random.normal(11.5, 1.2, n_muestras),
    'ph': np.random.normal(7.4, 0.3, n_muestras),
    'ce_ds_m': np.random.normal(1.2, 0.15, n_muestras),
    'cos_pct': np.random.normal(1.4, 0.25, n_muestras),
    'caco3_pct': np.random.normal(3.8, 0.5, n_muestras),
    'cbm_mg_kg': np.random.normal(140.0, 18.0, n_muestras)
}

df_ref = pd.DataFrame(ref_data)
df_agri = pd.DataFrame(agri_data)
df = pd.concat([df_ref, df_agri], ignore_index=True)

# Guardar tabla de datos simulados
df.to_csv('datos_suelo_maipo_simulados.csv', index=False)
print("--- DATOS SIMULADOS CARGADOS EXITOSAMENTE ---")
print(f"Total de registros: {len(df)} (30 Referencia / 30 Agrícola)\n")

# 2. Normalización de Indicadores (Scoring Functions: 0 a 1)
def score_more_is_better(x):
    return (x - x.min()) / (x.max() - x.min())

def score_less_is_better(x):
    return (x.max() - x) / (x.max() - x.min())

df_scored = pd.DataFrame()
df_scored['db_g_cm3'] = score_less_is_better(df['db_g_cm3'])
df_scored['tp_pct'] = score_more_is_better(df['tp_pct'])
df_scored['awc_pct'] = score_more_is_better(df['awc_pct'])
df_scored['ph'] = score_less_is_better(df['ph'])
df_scored['ce_ds_m'] = score_less_is_better(df['ce_ds_m'])
df_scored['cos_pct'] = score_more_is_better(df['cos_pct'])
df_scored['caco3_pct'] = score_less_is_better(df['caco3_pct'])
df_scored['cbm_mg_kg'] = score_more_is_better(df['cbm_mg_kg'])

# 3. Cálculo del Índice de Salud del Suelo (SHI)
df['SHI'] = df_scored.mean(axis=1)

# 4. Cuantificación de la Brecha de Salud del Suelo (SHG)
shi_ref = df[df['tratamiento'] == 'Referencia_Nativa']['SHI'].mean()
shi_agri = df[df['tratamiento'] == 'Agricola_Vinis']['SHI'].mean()
shg = shi_ref - shi_agri

print("==================================================")
print(" RESULTADOS DE LA BRECHA DE SALUD DEL SUELO (SHG)")
print("==================================================")
print(f"SHI Promedio Sitio Referencia Nativa (Genosoil): {shi_ref:.3f}")
print(f"SHI Promedio Sistema Agrícola Vitícola (Phenosoil): {shi_agri:.3f}")
print(f"Brecha de Salud del Suelo (SHG = SHI_ref - SHI_agri): {shg:.3f}")
print("==================================================")
