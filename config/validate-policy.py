"""Valida la politica central de seguridad."""

import sys
from pathlib import Path
import yaml

try:
    path = Path(__file__).with_name("security-policy.yaml")
    policy = yaml.safe_load(path.read_text())

    # Definir la politica minima obligatoria.
    expected = {
        "secrets": {"block_on_detection": True},
        "sast": {"block_on_detection": True},
        "sca": {"block": ["HIGH", "CRITICAL"]},
        "iac": {"block": ["HIGH", "CRITICAL"]},
        "containers": {"block": ["HIGH", "CRITICAL"]},
        "dast": {
            "block": ["High", "Medium"],
            "warn": ["Low"],
            "report": ["Informational"]
        },
        "execution": {"fail_closed": True}
    }

    # Verificar la estructura.
    if not isinstance(policy, dict):
        raise ValueError("Politica invalida")

    # Verificar cada seccion obligatoria.
    for section, rules in expected.items():
        if policy.get(section) != rules:
            raise ValueError(f"Politica incorrecta: {section}")

    print("[OK] Politica de seguridad validada")

except (OSError, ValueError, TypeError, yaml.YAMLError) as exc:
    print(f"[BLOQUEADO] {exc}")
    sys.exit(1)

sys.exit(0)
