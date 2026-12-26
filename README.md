# DevSecOps Security Pipeline

**v0.4 en desarrollo | GitHub Actions | Security Gate**

Laboratorio educativo de ciberseguridad orientado a
automatizar controles de seguridad antes del despliegue
de aplicaciones desarrolladas con IA.

## Objetivo

Reducir el riesgo de integrar cambios defectuosos
mediante controles automatizados, pruebas funcionales
y evidencias verificables.

## Controles implementados

| Control | Herramienta | Entorno |
|---|---|---|
| Secret scanning | Gitleaks | Local |
| SAST | Semgrep | Local |
| SCA | Trivy | Local |
| IaC | Trivy | Local |
| Evaluación DAST | OWASP ZAP + Python | Local |
| Container security | Trivy | Local |
| Pruebas funcionales | Python unittest | Local y CI |

## Evolución del proyecto

### v0.1
- Integración inicial de seis controles.
- Decisión centralizada mediante Bash.

### v0.2
- Aplicación Flask.
- Política centralizada mediante YAML.
- Pruebas funcionales.

### v0.3
- Ejecución individual de controles.
- Informes CSV.
- Clasificación PASS, FAIL, ERROR y SKIPPED.
- Medición de tiempos.

### v0.4
- Integración continua mediante GitHub Actions.
- Protección de la rama develop-v0.4.
- Validación obligatoria de Pull Requests.
- Cinco pruebas funcionales.
- Seis pruebas de regresión.
- Conservación de informes durante 14 días.

## Resultados verificados

- Bloqueo de integración ante una prueba fallida.
- Recuperación tras corregir el cambio.
- Conservación de evidencias incluso ante fallos.
- Validación automática de pruebas de regresión.

## Limitaciones

La integración continua ejecuta actualmente uno de
los siete controles del Security Gate, además de
las pruebas de regresión.

Los seis controles restantes requieren integración
en GitHub Actions.

La validación parcial no autoriza despliegues
en producción.

## Documentación

- [Integración continua](.github/workflows/ci.yml)

- [Diagnóstico](docs/DIAGNOSTICO.md)
- [Incidencias](docs/INCIDENCIAS.md)
- [Gestión de excepciones](docs/EXCEPCIONES.md)
- [Limitaciones](docs/LIMITACIONES.md)
- [Hoja de ruta](docs/ROADMAP.md)

## Uso responsable

Proyecto educativo y defensivo destinado a
entornos propios o autorizados.
