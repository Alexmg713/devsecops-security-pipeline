#!/usr/bin/env bash

# Comprobar la disponibilidad de Docker
# antes de iniciar el pipeline.

set -u

# Verificar que Docker está instalado.
if ! command -v docker >/dev/null 2>&1; then
    echo "[ERROR] Docker no está instalado."
    exit 1
fi

# Utilizar Docker sin privilegios adicionales por defecto.
DOCKER_CMD=(docker)

# Permitir sudo únicamente cuando se solicite
# expresamente desde el laboratorio local.
if [[ "${1:-}" == "--sudo" && $# -eq 1 ]]; then
    DOCKER_CMD=(sudo -n docker)
elif [[ $# -ne 0 ]]; then
    echo "[ERROR] Argumentos incorrectos."
    exit 1
fi

# Comprobar la comunicación con el servicio Docker.
if ! "${DOCKER_CMD[@]}" info --format '{{.ServerVersion}}'; then
    echo "[ERROR] No se puede acceder a Docker."
    exit 1
fi

echo "[OK] Docker disponible."
exit 0
