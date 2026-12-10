#!/usr/bin/env python3
"""Seraphiel Council CLI (v0.1).

Usage:
    python3 cli.py "minha pergunta" [--council dev] [--mode leve]
    python3 cli.py build "SaaS de superendividamento" [--mode completo]
    python3 cli.py --offline "minha pergunta"   # local-only fallback

User-facing messages in Portuguese. No real LLM call in v0.1.
"""
from __future__ import annotations

import argparse
import json
import sys

from council import __version__
from council.core.orchestrator import Orchestrator


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="council",
                                     description="Seraphiel Council v0.1")
    parser.add_argument("command", nargs="?", default="ask",
                        help="'ask' ou 'build'")
    parser.add_argument("question", nargs="?", default="",
                        help="pergunta ou descrição do SaaS")
    parser.add_argument("--council", default="dev")
    parser.add_argument("--mode", default="leve")
    parser.add_argument("--offline", action="store_true",
                        help="somente modelo local (Ollama)")
    parser.add_argument("--version", action="store_true")
    args = parser.parse_args(argv)
    if args.version:
        print(f"Seraphiel Council v{__version__}")
        return 0
    if not args.question:
        parser.print_help()
        return 2
    question = args.question
    if args.command == "build":
        question = f"Construir SaaS: {question}"
    orch = Orchestrator(mode=args.mode, council_name=args.council)
    result = orch.run(question)
    print(result["synthesis"])
    print(f"Modo: {result['mode']} | Conselho: {result['council']} | "
          f"run_id: {result['run_id']}")
    if args.offline:
        print("Modo local ativado (Ollama) — nada sai da sua máquina.")
    if result["needs_human_approval"]:
        print("Aprovação humana necessária antes de deploy. Digite 'aprovo' para continuar.")
    print(json.dumps({k: result[k] for k in ("run_id", "mode", "council")},
                     ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
