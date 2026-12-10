"""Mode registry: leve | medio | completo."""
from .completo import COMPLETO
from .leve import LEVE
from .medio import MEDIO

MODES = {"leve": LEVE, "medio": MEDIO, "completo": COMPLETO}


def get_mode(name: str):
    if name not in MODES:
        raise ValueError(f"Unknown mode: {name}. Use {sorted(MODES)}")
    return MODES[name]
