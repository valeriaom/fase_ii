import pytest
from fastapi.testclient import TestClient
from app.main import api
from training.pipeline import synthetic_data,train
from mlops.quality import validate_dataset
from mlops.registry import register_model,verify_model
from mlops.drift import psi
from mlops.optimization import evaluate_thresholds

def test_data_quality():
    assert validate_dataset(synthetic_data(300,42))['status']=='pass'
def test_missing_column():
    with pytest.raises(ValueError):validate_dataset(synthetic_data(300,42).drop(columns=['salida']))
def test_invalid_range():
    data=synthetic_data(300,42);data.loc[0,'variacion_dispersion']=2
    with pytest.raises(ValueError):validate_dataset(data)
def test_sha_registry(tmp_path):
    train(tmp_path/'model',n=400,seed=42)
    registry=register_model(tmp_path/'model',str(tmp_path/'registry.json'),'test-commit')
    assert len(registry['model_sha256'])==64
    assert verify_model(tmp_path/'model',str(tmp_path/'registry.json'))
    with (tmp_path/'model'/'model.joblib').open('ab') as f:f.write(b'changed')
    with pytest.raises(ValueError):verify_model(tmp_path/'model',str(tmp_path/'registry.json'))
def test_psi_identical():
    a=synthetic_data(300,42).antiguedad_meses
    assert psi(a,a)==pytest.approx(0)
def test_psi_shift():
    a=synthetic_data(1000,42).variacion_dispersion
    assert psi(a,(a+.5).clip(-1,1))>psi(a,a)
def test_threshold_research(tmp_path):
    report=evaluate_thresholds(str(tmp_path/'experiment.json'))
    assert report['selected_candidate']['f2']>=report['baseline']['f2']
def test_operational_metrics():
    client=TestClient(api);client.get('/health')
    result=client.get('/metrics')
    assert result.status_code==200 and result.json()['requests']>=1
    assert 'saldo_promedio' not in result.text
