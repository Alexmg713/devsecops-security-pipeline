import csv
import sys
from collections import Counter

try:
    with open(sys.argv[1]) as f:
        reader = csv.DictReader(f)

        expected = [
            "control",
            "estado",
            "codigo_salida",
            "duracion_segundos"
        ]

        if reader.fieldnames != expected:
            print("[ERROR] Estructura CSV incorrecta.")
            sys.exit(1)

        rows = list(reader)
    if not rows:
        print("[ERROR] Informe sin resultados.")
        sys.exit(1)
    valid_states = {"PASS", "FAIL", "ERROR", "SKIPPED"}

    for row in rows:
        if None in row or any(
            value is None or not value.strip()
            for value in row.values()
        ):
            print("[ERROR] Registro incompleto o incorrecto.")
            sys.exit(1)
        if row["estado"] not in valid_states:
            print("[ERROR] Estado de diagnostico desconocido.")
            sys.exit(1)
        try:
            rc = int(row["codigo_salida"])
            duration = int(row["duracion_segundos"])

            if not 0 <= rc <= 255 or duration < 0:
                raise ValueError

        except (ValueError, TypeError):
            print("[ERROR] Valores numericos invalidos.")
            sys.exit(1)
        if row["estado"] == "PASS" and rc != 0:
            print("[ERROR] Estado y codigo incoherentes.")
            sys.exit(1)

        if row["estado"] in {"FAIL", "ERROR"} and rc == 0:
            print("[ERROR] Estado y codigo incoherentes.")
            sys.exit(1)

    controls = [row["control"] for row in rows]

    if len(controls) != len(set(controls)):
        print("[ERROR] Controles duplicados.")
        sys.exit(1)
    if "--full" in sys.argv[2:]:
        expected_controls = {
            "PRUEBAS", "SECRETOS", "SAST",
            "SCA", "IaC", "DAST", "CONTENEDORES"
        }

        if set(controls) != expected_controls:
            print("[ERROR] Cobertura de controles incorrecta.")
            sys.exit(1)
        if any(row["estado"] == "SKIPPED" for row in rows):
            print("[ERROR] Existen controles obligatorios omitidos.")
            sys.exit(1)

    if "--individual" in sys.argv[2:]:
        expected_controls = {
            "PRUEBAS", "SECRETOS", "SAST",
            "SCA", "IaC", "DAST", "CONTENEDORES"
        }

        executed = [
            row["control"] for row in rows
            if row["estado"] != "SKIPPED"
        ]

        args = sys.argv[2:]

        if len(args) != 2 or args[0] != "--individual":
            print("[ERROR] Argumentos individuales incorrectos.")
            sys.exit(1)

        selected = args[1]

        if selected not in expected_controls:
            print("[ERROR] Control seleccionado desconocido.")
            sys.exit(1)

        if set(controls) != expected_controls or executed != [selected]:
            print("[ERROR] Cobertura individual incorrecta.")
            sys.exit(1)

    counts = Counter(row["estado"] for row in rows)

    print("\n===== RESUMEN DE DIAGNOSTICO =====")

    for state in ("PASS", "FAIL", "ERROR", "SKIPPED"):
        print(f"{state}: {counts[state]}")

    print(f"Total de controles: {len(rows)}")

except (OSError, IndexError, KeyError, csv.Error) as exc:
    print(f"[ERROR] {exc}")
    sys.exit(1)
