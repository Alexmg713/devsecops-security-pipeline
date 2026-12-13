wControl individual pendiente#!/usr/bin/env bash
# Local educational gate. No deployment, no active network scanning.
set -u
BASE="$(cd -- "$(dirname -- "$0")" && pwd)" || exit 1
FAILED=0
MODE="all"
SELECTED=""
REPORT=""
IMAGE=""
# Validar la politica antes de ejecutar los controles.
if ! python "$BASE/config/validate-policy.py"; then
    echo "[BLOQUEADO] Politica de seguridad invalida."
    exit 1
fi

# Procesar los parametros de ejecucion.
if [[ "${1:-}" == "--all" ]]; then
    shift
elif [[ "${1:-}" == "--check" ]]; then
    MODE="individual"
    SELECTED="${2:-}"

    case "$SELECTED" in
        PRUEBAS|SECRETOS|SAST|SCA|IaC|DAST|CONTENEDORES)
            ;;
        *)
            echo "[ERROR] Control desconocido o no indicado."
            exit 1
            ;;
    esac

    shift 2
fi

if [[ "$MODE" == "all" ]]; then
    if [[ $# -eq 4 && $1 == --report && $3 == --image ]]; then
        REPORT="$2"
        IMAGE="$4"
    else
        echo "[ERROR] Parametros incorrectos."
        exit 1
    fi
else
    case "$SELECTED" in
        DAST)
            if [[ $# -ne 2 || "${1:-}" != "--report" || -z "${2:-}" ]]; then
                echo "[ERROR] DAST requiere --report FILE."
                exit 1
            fi
            REPORT="$2"
            ;;
        CONTENEDORES)
            if [[ $# -ne 2 || "${1:-}" != "--image" || -z "${2:-}" ]]; then
                echo "[ERROR] CONTENEDORES requiere --image LOCAL_IMAGE."
                exit 1
            fi
            IMAGE="$2"
            ;;
        *)
            if [[ $# -ne 0 ]]; then
                echo "[ERROR] Argumentos adicionales no permitidos."
                exit 1
            fi
            ;;
    esac

if [[ "$SELECTED" != "PRUEBAS" && "$SELECTED" != "DAST" && "$SELECTED" != "SECRETOS" && "$SELECTED" != "SAST" && "$SELECTED" != "SCA" && "$SELECTED" != "IaC" ]]; then
    echo "[ERROR] Control individual pendiente de validacion."
    exit 1
fi
fi

echo "[LAB] Evaluacion de seguridad v0.3."

# Inicializar el registro de diagnostico.
DIAG_DIR="$BASE/reports/diagnostics"

mkdir -p "$DIAG_DIR" || exit 1

RESULTS=$(mktemp "$DIAG_DIR/results-XXXXXXXX.csv") || exit 1

printf 'control,estado,codigo_salida,duracion_segundos\n' \
    > "$RESULTS" || exit 1

echo "[DIAGNOSTICO] Informe: $RESULTS"

should_run() {
    local label="$1"

    [[ "$MODE" == "all" || "$SELECTED" == "$label" ]]
}

run_check() {
    local label="$1"
    shift

    if ! should_run "$label"; then
        echo "[SKIPPED] $label"
        printf '%s,SKIPPED,0,0\n' "$label" \
            >> "$RESULTS" || exit 1
        return 0
    fi

    local start=$SECONDS
    local rc=0
    local state
    local duration

    printf '\n========== %s ==========\n' "$label"

    "$@" || rc=$?

    duration=$((SECONDS - start))

if [[ $rc -eq 0 ]]; then
    state="PASS"
    echo "[OK] $label"
elif [[ ( "$label" == "DAST" || "$label" == "SECRETOS" || "$label" == "SCA" || "$label" == "IaC" ) && $rc -eq 10 ]] ||
     [[ "$label" == "SAST" && $rc -eq 1 ]]; then
    state="FAIL"
    echo "[FAIL] $label"
    FAILED=1
else
    state="ERROR"
    echo "[ERROR] $label"
    FAILED=1
fi

    echo "[DIAGNOSTICO] Codigo de salida: $rc"
    echo "[DIAGNOSTICO] Duracion: ${duration}s"

    printf '%s,%s,%s,%s\n' \
        "$label" "$state" "$rc" "$duration" \
        >> "$RESULTS" || exit 1
}

secret_check() {
    local target
    local rc=0
    local result=0

    git -C "$BASE" rev-parse --is-inside-work-tree >/dev/null || return 1

    for target in "$BASE"/* "$BASE"/.[!.]* "$BASE"/..?*; do
        [[ -e "$target" ]] || continue

        case "${target##*/}" in
            .git|.venv|rootfs)
                continue
                ;;
        esac

        rc=0
        gitleaks dir "$target" --redact --exit-code 10 || rc=$?

        case "$rc" in
            0) ;;
            10) result=10 ;;
            *) return 1 ;;
        esac
    done

    rc=0
    gitleaks git "$BASE" --redact --exit-code 10 || rc=$?

    case "$rc" in
        0) ;;
        10) result=10 ;;
        *) return 1 ;;
    esac

    return "$result"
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
run_check SCA trivy fs --scanners vuln --severity HIGH,CRITICAL --exit-code 10 "$BASE/application"
# Analizar configuraciones inseguras de la aplicacion.
run_check IaC trivy config --severity HIGH,CRITICAL --exit-code 10 "$BASE/application"
# Evaluar el informe DAST con la politica central.
run_check DAST python "$BASE/dast/security-check.py" "$REPORT" --policy "$BASE/config/security-policy.yaml"
run_check CONTENEDORES container_check

# Generar el resumen de diagnostico.
SUMMARY_ARGS=()

if [[ "$MODE" == "all" ]]; then
    SUMMARY_ARGS+=(--full)
else
    SUMMARY_ARGS+=(--individual "$SELECTED")
fi


if ! python "$BASE/diagnostics/summary.py" "$RESULTS" "${SUMMARY_ARGS[@]}"; then
    echo "[ERROR] No se pudo generar el resumen."
    FAILED=1
fi

echo "[DIAGNOSTICO] Informe guardado en: $RESULTS"

printf '\n========== RESULTADO FINAL (LAB) ==========\n'

if [[ "$MODE" == "individual" ]]; then
    echo "[LAB] Evaluacion parcial: $SELECTED"

    if [[ "$FAILED" -eq 0 ]]; then
        echo "[OK] Control seleccionado superado."
    else
        echo "[BLOQUEADO] Control seleccionado no superado."
    fi

    echo "[AVISO] Evaluacion parcial. No autoriza despliegue."
else
    if [[ "$FAILED" -eq 0 ]]; then
        echo "[OK] Controles de laboratorio superados. No autoriza despliegue."
    else
        echo "[BLOQUEADO] Uno o mas controles no superados."
    fi
fi

exit "$FAILED"
