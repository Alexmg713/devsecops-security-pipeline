# Limitaciones de la versión v0.4

## Integración continua

- GitHub Actions ejecuta cinco pruebas funcionales
  y seis pruebas de regresión.
- Seis controles de seguridad permanecen pendientes
  de integración en CI.
- Un control SKIPPED no acredita cobertura.
- La validación parcial no autoriza despliegues.

## Cobertura de seguridad

- La detección positiva real de SCA e IaC sobre
  la versión actual requiere validación adicional.
- El informe DAST debe actualizarse para la
  nueva imagen de la aplicación.
- Los controles pueden producir falsos positivos
  y falsos negativos.

## Gestión del proyecto

- La protección de rama se ha validado en develop-v0.4.
- No se exige aprobación humana obligatoria
  durante el desarrollo individual.
- Los informes de GitHub Actions tienen una
  retención configurada de 14 días.
- La gestión de excepciones sigue siendo documental.

## Alcance

Proyecto educativo desarrollado en un laboratorio
controlado. No se ha validado un despliegue
completo en producción.

Las incidencias históricas se conservan en
INCIDENCIAS.md.
