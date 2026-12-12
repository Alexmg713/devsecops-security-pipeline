# DevSecOps Security Pipeline

**v0.2.0 | Educational prototype | Local Security Gate**

Proyecto de portfolio de ciberseguridad orientado a la
automatizacion de controles de seguridad en aplicaciones.

## Objetivo

Centralizar controles defensivos para identificar riesgos
antes del despliegue de aplicaciones desarrolladas con IA.

## Controles implementados

| Control | Herramienta |
|---|---|
| Secret scanning | Gitleaks |
| SAST | Semgrep |
| SCA | Trivy |
| IaC | Trivy |
| Evaluacion DAST | OWASP ZAP + Python |
| Container security | Trivy |
| Pruebas funcionales | Python unittest |

## Mejoras de la v0.2

- Integracion de una aplicacion Flask.
- Politica central de seguridad mediante YAML.
- Validacion de la politica de seguridad.
- Comportamiento fail-closed.
- Evaluacion de informes DAST.
- Verificacion de integridad mediante SHA-256.
- Investigacion documentada de vulnerabilidades.
- Procedimiento de gestion de excepciones.

## Resultados verificados

- Cinco pruebas funcionales superadas.
- Bloqueo ante informes DAST invalidos.
- Bloqueo ante severidades Medium y High en DAST.
- Deteccion de modificaciones en evidencias.
- Bloqueo ante una politica de seguridad invalida.
- Contenedor ejecutado con usuario no root.

## Estado actual

El Security Gate mantiene el bloqueo por vulnerabilidades
pendientes en la imagen Docker.

El proyecto es un laboratorio educativo y no constituye
una autorizacion de despliegue en produccion.

## Documentacion

- [Incidencias](docs/INCIDENCIAS.md)
- [Gestion de excepciones](docs/EXCEPCIONES.md)
- [Limitaciones](docs/LIMITACIONES.md)

## Proxima version: v0.3

- Ejecucion individual de controles.
- Diagnostico detallado de resultados.
- Distincion entre vulnerabilidades y errores de ejecucion.
- Informes individuales.
- Medicion de tiempos.
- Mejora de la trazabilidad.

## Uso responsable

Proyecto exclusivamente educativo y defensivo,
destinado a entornos propios o autorizados.
