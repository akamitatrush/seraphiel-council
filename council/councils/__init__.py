"""Council registry — pluggable like Enoch Oracle plug-ins."""
from .dev import DEV
from .seguranca import SEGURANCA
from .suporte import SUPORTE

COUNCILS = {"dev": DEV, "suporte": SUPORTE, "seguranca": SEGURANCA}


def get_council(name: str):
    if name not in COUNCILS:
        raise ValueError(f"Unknown council: {name}. Use {sorted(COUNCILS)}")
    return COUNCILS[name]
