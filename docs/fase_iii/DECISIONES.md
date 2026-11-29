# Fase III: decisiones y evidencia
## ADR-001
Datos sintéticos y semilla 42 por privacidad y reproducibilidad; ninguna conclusión sobre desempeño bancario real.
## ADR-002
Versionado ligero: commit Git + SHA-256 del modelo y metadatos; no equivale a registro ML productivo gestionado.
## ADR-003
Despliegue continuo de simulación en runner aislado de GitHub Actions, desde configuración declarativa `config/deployment.json`, sujeto a CI. No hay Cloud Run ni reconciliador GitOps permanente.
## ADR-004
Monitoreo de instancia por `/metrics` y auditoría JSON sin atributos de clientes; contadores se reinician al reiniciar contenedor.
## ADR-005
PSI y optimización F2 basados en datos sintéticos: el nuevo umbral es solo candidato de investigación.
## Evidencias
Descargar desde la ejecución más reciente de GitHub Actions los artefactos `evidence-<sha>` y `deploy-evidence-<sha>`. Comprobar job exitoso antes de declarar despliegue demostrado.
