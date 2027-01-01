#!/usr/bin/env python3
"""Scanner somente leitura para triagem de auditoria Flutter.

Não prova defeito: aponta lugares para o auditor confirmar com contexto
e medição. Não acessa rede, não escreve arquivos e não lê segredos.
Uso: python3 scripts/flutter_audit_scan.py <raiz-do-projeto> [--json]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

RULES = [
    ("large-file", re.compile(r"^"), "Arquivo Dart grande; avalie dividir por responsabilidade."),
    ("set-state", re.compile(r"\bsetState\s*\("), "setState: confirme escopo de rebuild."),
    ("list-children", re.compile(r"\b(?:ListView|GridView)\s*\([^)]*children\s*:", re.S), "Lista com children: confirme se precisa virtualizar."),
    ("shrink-wrap", re.compile(r"shrinkWrap\s*:\s*true"), "shrinkWrap: confirme custo de layout."),
    ("print", re.compile(r"(?<![\w.])print\s*\("), "print em código: prefira logger sanitizado."),
    ("todo", re.compile(r"\b(?:TODO|FIXME|HACK)\b"), "Marcador de dívida técnica."),
    ("dynamic", re.compile(r"\bdynamic\b"), "dynamic: confirme se um tipo forte é viável."),
    ("force-unwrap", re.compile(r"\w!(?=[.;,)\]]|\s*$)"), "Force unwrap: confirme caminho de falha."),
]
LARGE_FILE_LINES = 800


def mask(line: str) -> str:
    """Mascara literais para o relatório não vazar segredo nem dado pessoal."""
    line = re.sub(r"'[^']*'|\"[^\"]*\"", "'…'", line)
    return re.sub(r"\b\d{6,}\b", "…", line)
SKIP_DIRS = {".git", ".dart_tool", "build", "ios", "android", "macos", "windows", "linux"}


def scan(root: Path) -> dict:
    findings = []
    dart_files = []
    for path in root.rglob("*.dart"):
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        if path.name.endswith((".g.dart", ".freezed.dart", ".gr.dart")):
            continue
        dart_files.append(path)
    for path in sorted(dart_files):
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        lines = text.splitlines()
        rel = str(path.relative_to(root))
        if len(lines) > LARGE_FILE_LINES:
            findings.append({"rule": "large-file", "file": rel, "line": 1,
                             "detail": f"{len(lines)} linhas",
                             "hint": "Arquivo Dart grande; avalie dividir por responsabilidade."})
        for rule, pattern, hint in RULES[1:]:
            for match in pattern.finditer(text):
                line = text.count("\n", 0, match.start()) + 1
                findings.append({"rule": rule, "file": rel, "line": line,
                                 "detail": mask(lines[line - 1].strip())[:140], "hint": hint})
    pubspec = root / "pubspec.yaml"
    deps = []
    if pubspec.exists():
        text = pubspec.read_text(encoding="utf-8", errors="ignore")
        for name in ("flutter_riverpod", "flutter_bloc", "provider", "get", "go_router",
                     "dio", "http", "supabase_flutter"):
            if re.search(rf"^\s{{2}}{re.escape(name)}\s*:", text, re.M):
                deps.append(name)
        if "dio" in deps and "http" in deps:
            findings.append({"rule": "duplicate-http", "file": "pubspec.yaml", "line": 1,
                             "detail": "dio + http", "hint": "Confirme se os dois clientes HTTP têm donos distintos."})
    return {"root": str(root), "dart_files": len(dart_files),
            "detected_dependencies": deps, "findings": findings}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if not args.root.is_dir():
        print(f"Diretório não encontrado: {args.root}", file=sys.stderr)
        return 2
    result = scan(args.root)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Arquivos Dart: {result['dart_files']}")
        print(f"Dependências detectadas: {', '.join(result['detected_dependencies']) or 'nenhuma conhecida'}")
        for f in result["findings"]:
            print(f"[{f['rule']}] {f['file']}:{f['line']} — {f['detail']} | {f['hint']}")
        print(f"Total de sinais para confirmar: {len(result['findings'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
