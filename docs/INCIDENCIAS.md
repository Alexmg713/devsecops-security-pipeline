# Incidencias de seguridad — v0.2

## INC-001 — Detección de setuptools mediante SBOM

- Herramienta: Trivy.
- Vulnerabilidad: CVE-2025-47273.
- Severidad: HIGH.
- Versión detectada: 70.3.0.
- Imágenes analizadas: python:3.14-slim y python:3.14-alpine.
- Origen de la detección: SBOM.

### Investigación realizada

- Comprobación mediante pip show.
- Búsqueda de archivos dentro del contenedor.
- Limpieza de caché del escáner.
- Actualización de la imagen base.
- Evaluación de una imagen alternativa.
- Análisis del informe JSON.

### Conclusión provisional

Existe una discrepancia entre el inventario SBOM y los componentes localizados en el contenedor.

No se dispone de evidencias suficientes para clasificar el hallazgo como falso positivo.

### Estado

Pendiente de resolución. El bloqueo de seguridad permanece activo.

### Resultados de la investigacion ampliada

- Componente declarado en el SBOM CycloneDX de pip.
- Version declarada: setuptools 70.3.0.
- Paquete no localizado mediante pip show.
- Metadatos de instalacion no encontrados.
- Trivy rootfs reproduce la deteccion.
- No existe un directorio setuptools en pip/_vendor.
- Se identifica la presencia de pkg_resources.

### Decision de seguridad

Clasificacion: pendiente de confirmacion.

No existen evidencias suficientes para declarar
un falso positivo.

Se mantiene el bloqueo de seguridad.
No se autoriza ninguna excepcion.
