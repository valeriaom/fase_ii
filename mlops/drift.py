import json
from pathlib import Path
import numpy as np
from training.pipeline import synthetic_data
def psi(reference,current,bins=10):
    a=np.asarray(reference,dtype=float);b=np.asarray(current,dtype=float)
    if min(len(a),len(b))<20 or not(np.isfinite(a).all() and np.isfinite(b).all()):
        raise ValueError('Distribuciones invalidas')
    edges=np.unique(np.quantile(a,np.linspace(0,1,bins+1)))
    if len(edges)<3: raise ValueError('Variable sin variacion')
    edges[0]=-np.inf;edges[-1]=np.inf
    p=np.maximum(np.histogram(a,bins=edges)[0]/len(a),1e-5)
    q=np.maximum(np.histogram(b,bins=edges)[0]/len(b),1e-5)
    return float(np.sum((q-p)*np.log(q/p)))
def simulate_monitoring(output='evidence/drift_simulation.json'):
    reference=synthetic_data(4000,42);stable=synthetic_data(2000,44);shifted=stable.copy()
    shifted['variacion_dispersion']=(shifted['variacion_dispersion']+.35).clip(-1,1)
    scores={col:{'reference_vs_stable':round(psi(reference[col],stable[col]),6),
                 'reference_vs_shifted':round(psi(reference[col],shifted[col]),6)}
            for col in ['antiguedad_meses','saldo_promedio','variacion_dispersion','num_productos']}
    output_data={'method':'PSI decile quantiles','scope':'synthetic drift simulation only',
                 'thresholds':'heuristic, NOT validated production alert thresholds','results':scores}
    path=Path(output);path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(output_data,indent=2))
    return output_data
if __name__=='__main__': print(json.dumps(simulate_monitoring(),indent=2))
