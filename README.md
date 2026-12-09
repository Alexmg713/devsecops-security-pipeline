# DevSecOps Security Pipeline

**v0.1 · Educational prototype · Local security gate**

Proyecto de portfolio de ciberseguridad centrado en automatizar controles de seguridad antes del despliegue. Realizado en un laboratorio aislado con Kali Linux, Git y Docker.

## Objetivo

Centralizar seis controles defensivos. Si falla cualquiera, el script termina con código `1`; si todos se superan, termina con `0`. En esta versión los controles analizan ejemplos independientes: **el resultado no autoriza un despliegue real**.

```mermaid
flowchart TD
  A[Ejemplos de laboratorio] --> B[Security Gate local]
  B --> C[Gitleaks: secretos]
  B --> D[Semgrep: SAST]
  B --> E[Trivy: SCA e IaC]
  B --> F[ZAP: informe pasivo]
  B --> G[Trivy: imagen Docker]
  C --> H[Decisión agregada]
  D --> H
  E --> H
  F --> H
  G --> H
  H --> I[Resultado de laboratorio: 0 o 1]
```

| Control | Herramienta | Política |
|---|---|---|
| Secret scanning | Gitleaks | Bloquear secretos en archivos e historial Git |
| SAST | Semgrep | Bloquear coincidencias con una regla local de SQL inseguro |
| SCA | Trivy | Bloquear HIGH y CRITICAL |
| IaC | Trivy | Bloquear HIGH y CRITICAL |
| DAST | OWASP ZAP + Python | Evaluar informe pasivo; bloquear Medium y High |
| Container security | Trivy | Bloquear HIGH y CRITICAL, incluidas las no corregibles |

## Resultados

En diciembre de 2026 se realizaron siete laboratorios en máquinas virtuales. Se validaron el bloqueo y la aprobación simulada del script maestro. Véase [resultados y limitaciones](docs/RESULTADOS.md). Este paquete reconstruye y adapta los ejemplos a rutas portables; no es una copia directa de la máquina virtual.

## Ejecución

Requisitos: Linux, Bash, Git, Python 3 con PyYAML, Gitleaks, Semgrep, Trivy y acceso a Docker. Instala las herramientas desde sus fuentes oficiales. No ejecutes todo como root. No instales las dependencias del ejemplo solo para escanearlas. Ejecuta desde un clon Git inicializado, con las herramientas en PATH y una imagen Alpine local disponible:

```bash
python3 -m unittest discover -s tests -v
bash security-gate.sh --demo
```

`--demo` usa un informe DAST sintético. No es una autorización de publicación. La imagen `alpine:latest` reproduce la demostración histórica y no constituye una recomendación de producción. Los hallazgos de los escáneres pueden variar.

Para evaluar un informe pasivo real ya exportado de ZAP y una imagen local propia:

```bash
bash security-gate.sh --report /ruta/al/informe.json --image mi-imagen:version
```

El informe debe proceder de una revisión real, reciente y autorizada. La v0.1 no acredita esa procedencia ni la cobertura. El evaluador rechaza informes sin sitios o sin alertas; un informe legítimo con cero alertas necesita revisión manual hasta implementar validación de cobertura. No subir informes reales al repositorio.

## Próxima versión

Consulta la [hoja de ruta](docs/ROADMAP.md). No existe todavía CI/CD ni una aplicación común para los seis controles. Las pruebas de esta distribución utilizan datos sintéticos y sustitutos de escáneres, no sustituyen ejecutar los escáneres reales.

## Uso responsable

Proyecto exclusivamente educativo y defensivo, sobre código, imágenes y entornos propios o autorizados. No contiene credenciales reales, informes privados ni cargas de explotación. Las herramientas de terceros conservan sus licencias.
