# Fase II | Portabilidad de nómina (MVP académico)

Prototipo de inferencia para analizar riesgo **sintético** de salida por portabilidad de nómina. No utiliza información de clientes reales y **no está validado para decisiones comerciales**.

## Requisitos

Python 3.11; Docker Desktop para ejecución de contenedor.

## Reproducción

```bash
python -m pip install -r requirements.txt
python -m training.pipeline
python -m pytest -q
uvicorn app.main:api --host 127.0.0.1 --port 8080
```

Interfaz: http://localhost:8080/ ; OpenAPI: http://localhost:8080/docs

## Contenedor

```bash
docker build -t portabilidad-demo:1.0 .
docker run --rm -p 8080:8080 portabilidad-demo:1.0
curl http://localhost:8080/health
```

## Estado de verificación

El entrenamiento y las pruebas de FastAPI se ejecutaron en el notebook. La construcción/ejecución Docker y el despliegue Cloud Run requieren validación adicional; no se consideran realizados solo por la presencia del Dockerfile.

## Arquitectura

Frontend HTML y JavaScript → FastAPI (`/health`, `/metadata`, `/predict`) → pipeline scikit-learn serializado. Datos y etiquetas sintéticos con semilla 42; selección por PR-AUC de validación; test separado. Los artefactos `joblib` deben proceder únicamente de fuentes confiables.

## Despliegue propuesto

Construir imagen, cargar en Google Artifact Registry y desplegar en Cloud Run con autenticación habilitada. Configurar IAM y comprobar endpoints antes de habilitar acceso. Consultar `docs/estado_validacion.md`.


## Fase III — MLOps, GitOps y auditoría (rama `fase-iii`)

Esta rama incorpora un pipeline de demostración automatizada. Se mantiene `main` como referencia de la Fase II hasta validar las comprobaciones de la nueva fase.

### Ejecución local

```bash
python -m pip install -r requirements.txt
python -m training.pipeline
python -m pytest -q
python -m mlops.registry
python -m mlops.drift
python -m mlops.optimization
docker build -t portabilidad-demo:ci .
docker run --rm -p 8080:8080 portabilidad-demo:ci
```

### Componentes añadidos

- `mlops/quality.py`: contrato de datos con comprobaciones de columnas, nulos y rangos.
- `mlops/registry.py`: modelo versionado por `model_version`, commit y SHA-256.
- `mlops/drift.py`: PSI sobre una perturbación artificial, nunca deriva productiva.
- `mlops/optimization.py`: experimento F2 sobre validación; no modifica el umbral desplegado.
- `mlops/operations.py`: `GET /metrics` y auditoría JSON sin variables de clientes.
- `config/deployment.json`: despliegue declarativo de simulación.
- `.github/workflows/mlops.yml`: validación, pruebas, artefactos, construcción Docker y smoke test del despliegue efímero.

### Alcance y controles

La rama utiliza exclusivamente observaciones sintéticas. El despliegue en GitHub Actions es transitorio, no público ni persistente. No existe un reconciliador GitOps permanente, operación bancaria real, desempeño comercial comprobado ni intervención sobre personas.

**Evidencia de aceptación**: comprobar ambos trabajos del workflow en verde y descargar los artefactos publicados antes de declarar exitoso el CD. Documentar cualquier fallo de la ejecución en el reporte y conservar el commit identificado.
