#!/usr/bin/env bash
# Local educational gate. No deployment, no active network scanning.
set -u
BASE="$(cd -- "$(dirname -- "$0")" && pwd)" || exit 1
FAILED=0

if [[ $# -eq 1 && $1 == --demo ]]; then
    REPORT="$BASE/tests/fixtures/low.json"
    IMAGE="alpine:latest"
    echo '[DEMO] Synthetic DAST report; not a deployment approval.'
elif [[ $# -eq 4 && $1 == --report && $3 == --image ]]; then
    REPORT="$2"
    IMAGE="$4"
    echo '[LAB] Existing report and independent examples; not a deployment approval.'
else
    echo 'Usage: bash security-gate.sh --demo | --report FILE --image LOCAL_IMAGE' >&2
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
    # Require a local image; do not launch a container.
    docker image inspect "$IMAGE" >/dev/null &&
    trivy image --image-src docker --scanners vuln --severity HIGH,CRITICAL --exit-code 1 "$IMAGE"
}

run_check SECRETOS secret_check
run_check SAST semgrep scan --config "$BASE/labs/sast-scanning/rules/" --error --strict --no-git-ignore "$BASE/labs/sast-scanning/app.py"
run_check SCA trivy fs --scanners vuln --severity HIGH,CRITICAL --exit-code 1 "$BASE/labs/sca-scanning"
run_check IaC trivy config --severity HIGH,CRITICAL --exit-code 1 "$BASE/labs/iac-scanning"
run_check DAST python3 "$BASE/dast/security-check.py" "$REPORT"
run_check CONTENEDORES container_check

printf '\n========== RESULTADO FINAL (LAB) ==========\n'
if [[ $FAILED -eq 0 ]]; then
    echo '[OK] Controles de laboratorio superados. No autoriza despliegue.'
else
    echo '[BLOQUEADO] Uno o mas controles no superados.'
fi
exit "$FAILED"
