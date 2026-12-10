#!/usr/bin/env python3
"""Seraphiel Council HTTP API (v0.1, stdlib only).

    python3 api.py            # http://127.0.0.1:8000
    GET  /saude               -> {"status": "ok", "versao": "0.1.0"}
    POST /perguntar {"pergunta": "...", "conselho": "dev", "modo": "leve"}

No real LLM call in v0.1; answers come from the stub provider.
"""
from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from council import __version__
from council.core.orchestrator import Orchestrator


class Handler(BaseHTTPRequestHandler):
    def _send(self, code: int, payload: dict) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802 - stdlib name
        if self.path == "/saude":
            self._send(200, {"status": "ok", "versao": __version__})
        else:
            self._send(404, {"erro": "rota não encontrada"})

    def do_POST(self) -> None:  # noqa: N802 - stdlib name
        if self.path != "/perguntar":
            self._send(404, {"erro": "rota não encontrada"})
            return
        length = int(self.headers.get("Content-Length", 0))
        try:
            data = json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError:
            self._send(400, {"erro": "JSON inválido"})
            return
        pergunta = data.get("pergunta", "")
        if not pergunta:
            self._send(400, {"erro": "campo 'pergunta' é obrigatório"})
            return
        orch = Orchestrator(mode=data.get("modo", "leve"),
                            council_name=data.get("conselho", "dev"))
        result = orch.run(pergunta)
        self._send(200, {"sintese": result["synthesis"],
                         "run_id": result["run_id"],
                         "precisa_aprovacao": result["needs_human_approval"]})

    def log_message(self, *args) -> None:  # keep test output clean
        pass


def main(port: int = 8000) -> None:
    print(f"Seraphiel Council API v{__version__} em http://127.0.0.1:{port}")
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()


if __name__ == "__main__":
    main()
