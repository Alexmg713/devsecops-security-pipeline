# Estados de diagnostico - v0.3

- PASS: Control superado.
- FAIL: Incumplimiento de seguridad detectado.
- ERROR: Error tecnico o resultado no verificable.
- SKIPPED: Control no ejecutado.

## Reglas de seguridad

- FAIL y ERROR mantienen el bloqueo.
- SKIPPED no acredita que un control se haya superado.
- Una evaluacion parcial no sustituye la completa.
- Los resultados desconocidos mantienen el bloqueo.

## Clasificacion de resultados

- PASS: ejecucion correcta y control superado.
- FAIL: incumplimiento de seguridad confirmado.
- ERROR: fallo tecnico o resultado no verificable.
- SKIPPED: control no ejecutado.

## Reglas de interpretacion

- Los codigos de salida dependen de cada herramienta.
- Un codigo distinto de cero no implica necesariamente
  una vulnerabilidad.
- Los resultados ambiguos se clasifican como ERROR.
- FAIL y ERROR mantienen el bloqueo de seguridad.

## Versiones verificadas

- Gitleaks: 8.26.0-1+b1.
- Trivy: 0.76.2-0kali1.
- Semgrep: 1.188.0.
- Python: 3.14.10.

Las versiones de Gitleaks y Trivy se han obtenido
mediante el gestor de paquetes dpkg.

## Codigos de salida DAST

- 0: PASS. Politica superada.
- 10: FAIL. Incumplimiento de seguridad.
- 1: ERROR. Error tecnico capturado.
- Otros codigos: ERROR.

FAIL y ERROR mantienen el bloqueo global.
Clasificacion verificada mediante pruebas sinteticas.

## Control SECRETOS (Gitleaks)

- 0: PASS. Sin secretos detectados.
- 10: FAIL. Secretos detectados.
- Otros códigos: ERROR. Fallo técnico.
- Análisis de archivos actuales e historial Git.
- Descubrimiento automático de nuevos archivos.
- Exclusiones en raíz: .git, .venv y rootfs.
- FAIL y ERROR mantienen el bloqueo global.
- Ejecución individual mediante --check SECRETOS.

Validado mediante pruebas sintéticas y ejecución
real sobre el repositorio del laboratorio.

## Control SAST (Semgrep)

- Version: 1.188.0.
- 0: PASS. Sin hallazgos.
- 1: FAIL. Hallazgos detectados.
- Otros codigos: ERROR. Fallo tecnico.
- 151 reglas de Python ejecutadas.
- Exclusiones predeterminadas de tests y cache.
- Clasificacion validada mediante pruebas sinteticas.
- Ejecucion individual mediante --check SAST.

## Control SCA (Trivy)

- Analisis de dependencias de la aplicacion.
- Severidades evaluadas: HIGH y CRITICAL.
- 0: PASS. Sin hallazgos de dichas severidades.
- 10: FAIL. Vulnerabilidades detectadas.
- Otros codigos: ERROR. Fallo tecnico.
- Base de vulnerabilidades actualizada.
- Clasificacion validada mediante pruebas sinteticas.
- Ejecucion individual mediante --check SCA.
- Version del paquete: 0.76.2-0kali1 (APT).
- El ejecutable informa de la version como dev.
- Analisis real de laboratorio: PASS, codigo 0.
- Deteccion positiva real pendiente de validacion.

## Control IaC (Trivy)

- Analisis de configuraciones inseguras.
- Severidades evaluadas: HIGH y CRITICAL.
- 0: PASS. Sin hallazgos de dichas severidades.
- 10: FAIL. Configuraciones inseguras detectadas.
- Otros codigos: ERROR. Fallo tecnico.
- Dockerfile analizado correctamente.
- Clasificacion validada mediante pruebas sinteticas.
- Ejecucion individual mediante --check IaC.
- Analisis real de laboratorio: PASS, codigo 0.
- Deteccion positiva real pendiente de validacion.

## Validacion integral v0.3

- Controles superados: 7/7.
- Pruebas de regresion superadas: 11/11.
- Imagen base migrada a Python Alpine.
- Reduccion del tamano: 150 MB a 54 MB (64%).
- Contenedor sin hallazgos HIGH o CRITICAL.
- Aplicacion funcional con usuario no root.
- Evaluacion integral: PASS, codigo 0.

## Limitaciones pendientes

- Deteccion positiva real de SCA e IaC.
- Actualizacion del informe DAST para la nueva imagen.
- Validacion en laboratorio, no autoriza despliegue.
