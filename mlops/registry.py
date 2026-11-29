import hashlib,json,os
from pathlib import Path
def register_model(model_dir='model',output='evidence/model_registry.json',git_sha=None):
    root=Path(model_dir); artifact=root/'model.joblib'; meta=json.loads((root/'model_metadata.json').read_text())
    data={'model_version':meta['model_version'],'selected_model':meta['model_name'],
          'git_commit':git_sha or os.getenv('GITHUB_SHA','local-uncommitted'),
          'model_sha256':hashlib.sha256(artifact.read_bytes()).hexdigest(),
          'size_bytes':artifact.stat().st_size,'feature_contract':meta['features'],
          'source':'training.pipeline','data_kind':'synthetic','seed':meta['seed']}
    dst=Path(output);dst.parent.mkdir(parents=True,exist_ok=True);dst.write_text(json.dumps(data,indent=2))
    return data
def verify_model(model_dir='model',registry_file='evidence/model_registry.json'):
    registry=json.loads(Path(registry_file).read_text())
    digest=hashlib.sha256((Path(model_dir)/'model.joblib').read_bytes()).hexdigest()
    if registry['model_sha256']!=digest: raise ValueError('SHA-256 no coincide')
    return True
if __name__=='__main__': print(json.dumps(register_model(),indent=2))
