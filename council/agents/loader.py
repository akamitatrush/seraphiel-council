"""Load roles from roles.yaml (tiny subset parser, stdlib only).

Each role is ``- name: X`` followed by ``key: value`` lines.
No PyYAML dependency in v0.1.
"""
from __future__ import annotations

import pathlib


def load_roles(path: str | pathlib.Path | None = None) -> list:
    path = pathlib.Path(path or pathlib.Path(__file__).with_name("roles.yaml"))
    roles, current = [], None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("- "):
            current = {}
            roles.append(current)
            line = line[2:]
        if current is not None and ":" in line:
            key, value = line.split(":", 1)
            current[key.strip()] = value.strip()
    return roles


def role_names(path=None) -> list:
    return [r["name"] for r in load_roles(path)]
