import pandas as pd
FEATURES=['antiguedad_meses','saldo_promedio','variacion_dispersion','num_productos','actividad_reciente']
def validate_dataset(data:pd.DataFrame):
    columns=FEATURES+['salida']
    missing=sorted(set(columns)-set(data.columns))
    if missing: raise ValueError(f'Columnas ausentes: {missing}')
    if data.empty or data[columns].isna().any().any(): raise ValueError('Datos vacios o nulos')
    bounds={'antiguedad_meses':(0,180),'saldo_promedio':(0,1000000),'variacion_dispersion':(-1,1),
            'num_productos':(1,15),'actividad_reciente':(0,1),'salida':(0,1)}
    for col,(low,high) in bounds.items():
        if not pd.api.types.is_numeric_dtype(data[col]) or not data[col].between(low,high).all():
            raise ValueError(f'Valor fuera de contrato: {col}')
    if data.salida.nunique()!=2: raise ValueError('Se requieren dos clases')
    return {'status':'pass','rows':len(data),'columns':columns,'nulls':0,'prevalence':float(data.salida.mean())}
