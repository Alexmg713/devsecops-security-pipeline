#!/usr/bin/env bash
# Local educational gate. No deployment, no active network scanning.
set -u
BASE="$(cd -- "$(dirname -- "$0")" && pwd)" || exit 1
FAILED=0
# Validar la politica antes de ejecutar los controles.
if ! python "$BASE/config/validate-policy.py"; then
    echo "[BLOQUEADO] Politica de seguridad invalida."
    exit 1
fi

# Exigir un informe y una imagen local.
if [[ $# -eq 4 && $1 == --report && $3 == --image ]]; then
    REPORT="$2"
    IMAGE="$4"
    echo "[LAB] Evaluacion de seguridad v0.2."
else
    echo "Usage: bash security-gate.sh --report FILE --image LOCAL_IMAGE" >&2
    exit 1
fi

run_check() {
    local label="$1"
    shift
    printf '\n========== %s ==========\n' "$label"
    if "$@"; then
        echo "[OK] $label"
    else
        echo "[BLOQUEADO] $label"
        FAILED=1
    fi
}

secret_check() {
    git -C "$BASE" rev-parse --is-inside-work-tree >/dev/null &&
    gitleaks dir "$BASE" --redact --exit-code 1 &&
    gitleaks git "$BASE" --redact --exit-code 1
}

container_check() {
    # Verificar que la imagen existe localmente.
    sudo docker image inspect "$IMAGE" >/dev/null || return 1

    # Analizar vulnerabilidades de la imagen.
    sudo trivy image --image-src docker --scanners vuln \
        --severity HIGH,CRITICAL --exit-code 1 "$IMAGE"
}

# Ejecutar las pruebas funcionales y de seguridad.
cd "$BASE" || exit 1
run_check PRUEBAS python -m unittest discover -s application/tests -v

run_check SECRETOS secret_check
# Analizar el codigo fuente de la aplicacion Flask.
run_check SAST "$HOME/DevSecOps-Lab/semgrep-env/bin/semgrep" scan --config p/python --error --strict --no-git-ignore "$BASE/application"
# Analizar las dependencias de la aplicacion Flask.
run_check SCA trivy fs --scanners vuln --severity HIGH,CRITICAL --exit-code 1 "$BASE/application"
# Analizar configuraciones inseguras de la aplicacion.
run_check IaC trivy config --severity HIGH,CRITICAL --exit-code 1 "$BASE/application"
# Evaluar el informe DAST con la politica central.
run_check DAST python "$BASE/dast/security-check.py" "$REPORT" --policy "$BASE/config/security-policy.yaml"
run_check CONTENEDORES container_check

printf '\n========== RESULTADO FINAL (LAB) ==========\n'
if [[ $FAILED -eq 0 ]]; then
    echo '[OK] Controles de laboratorio superados. No autoriza despliegue.'
else
    echo '[BLOQUEADO] Uno o mas controles no superados.'
fi
exit "$FAILED"
