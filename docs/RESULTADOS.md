# Resultados históricos de los siete laboratorios

Observaciones del laboratorio original (diciembre de 2026), no mediciones de una nueva ejecución del paquete. Se omiten informes originales, IP privadas, tokens y capturas con datos de sesión.

| Laboratorio | Resultado observado |
|---|---|
| Gitleaks | Detectó un token ficticio; hook pre-commit bloqueó el commit y permitió el código corregido. Historial: cero secretos en un commit. |
| Semgrep | Dos conjuntos genéricos no detectaron el ejemplo SQL. Una regla local detectó el patrón; tras parametrizar, cero hallazgos. |
| Trivy SCA | 62 hallazgos iniciales (7 críticos, 24 altos, 27 medios, 4 bajos). Tras actualizar: cero. Reintroducir Django antiguo produjo 22 hallazgos altos/críticos y bloqueo. |
| Trivy IaC | 3 fallos iniciales (latest, root, ausencia de HEALTHCHECK); después cero. Reintroducir root bloqueó el control. |
| ZAP DAST | 8 tipos de alertas pasivas: 4 medias, 3 bajas, 1 informativa. Bloqueo del informe real (1), aprobación de una prueba sintética de riesgo bajo (0). |
| Contenedores | 138 hallazgos en Python 3.9-slim-buster; 192 en Python 3.14-slim. Se bloqueó la imagen antigua y se aprobó Alpine en el análisis filtrado. Persistió un hallazgo de setuptools pese a instalar 84.2.1: origen sin resolver. |
| Integración | 5 controles aprobados y DAST bloqueado con informe real. 6 aprobados al utilizar el informe sintético en una copia de pruebas. |

## Limitaciones

- Las cantidades son hallazgos, no explotaciones demostradas ni necesariamente CVE únicos. Varían con la cobertura y la base de datos.
- SAST tiene una única regla local; no detecta todas las variantes.
- Se actualizaron versiones declaradas sin verificar compatibilidad funcional.
- El Dockerfile IaC es estático y no contiene una aplicación funcional. El Dockerfile de contenedores no garantiza que setuptools esté corregido.
- Trivy advirtió de la cobertura insuficiente de Debian sin soporte y de una versión Alpine no incluida en su lista EOL. Cero hallazgos no equivale a seguridad.
- ZAP fue pasivo, manual y autorizado. La aprobación sintética prueba la lógica, no la seguridad de Juice Shop.
- Los controles se probaron sobre distintos ejemplos. No existe todavía CI/CD.
