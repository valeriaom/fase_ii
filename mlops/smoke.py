import json
from pathlib import Path
from urllib.request import Request,urlopen
def smoke(base_url='http://127.0.0.1:8080', config='config/deployment.json'):
    cfg=json.loads(Path(config).read_text())
    with urlopen(base_url+cfg['health_path'],timeout=10) as response:
        health=json.load(response)
        assert response.status==200 and health['model_loaded']
    payload={'antiguedad_meses':48,'saldo_promedio':32000,'variacion_dispersion':-.15,'num_productos':4,'actividad_reciente':1}
    req=Request(base_url+cfg['predict_path'],method='POST',data=json.dumps(payload).encode(),
                headers={'Content-Type':'application/json'})
    with urlopen(req,timeout=10) as response:
        prediction=json.load(response)
        assert response.status==200 and 0<=prediction['probabilidad_salida']<=1
    return {'health':'pass','inference':'pass','mode':cfg['mode'],
            'probability':prediction['probabilidad_salida']}
if __name__=='__main__': print(json.dumps(smoke(),indent=2))
