#!/usr/bin/env python3
"""Static checks for the LUCH Grok Build client package. No network."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MCP_URL = "https://luch.lenarsalimov.ru/luch/core/mcp"
FORBIDDEN = (
    "browser-bridge",
    "browser-bridge-v1",
    "BEGIN PRIVATE",
    "AKIA",
    "ghp_",
    "gho_",
    "github_pat_",
    "xox",
    "sk-",
)
SKILLS = [
    "luch-automation-architect",
    "luch-browser",
    "luch-capabilities",
    "luch-computer",
    "luch-content-intelligence",
    "luch-control",
    "luch-crm-intelligence",
    "luch-developer-intelligence",
    "luch-dual-core-delivery",
    "luch-execution-intelligence",
    "luch-files",
    "luch-financial-intelligence",
    "luch-getcourse-sales",
    "luch-inbox-operator",
    "luch-instagram-intelligence",
    "luch-lead-intelligence",
    "luch-learning-intelligence",
    "luch-local-browser",
    "luch-marketing-intelligence",
    "luch-marketplace-intelligence",
    "luch-office-intelligence",
    "luch-personal-assistant",
    "luch-research-intelligence",
    "luch-revenue-operations",
    "luch-safety",
    "luch-school-curator",
    "luch-server",
    "luch-services",
    "luch-tabs",
    "luch-troubleshooting",
    "luch-workflows",
]


def fail(message: str) -> None:
    print(f"FAIL {message}")
    raise SystemExit(1)


def main() -> None:
    manifest_path = ROOT / ".grok-plugin" / "plugin.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("name") != "luch":
        fail("manifest name")
    if manifest.get("version") != "0.1.8":
        fail("manifest version")
    if manifest.get("license") != "Apache-2.0":
        fail("license field")
    logo = ROOT / manifest["logo"]
    if not logo.is_file() or logo.stat().st_size < 1000:
        fail("logo missing")
    if not (ROOT / "LICENSE").is_file():
        fail("LICENSE missing")
    mcp = json.loads((ROOT / ".mcp.json").read_text(encoding="utf-8"))
    servers = mcp.get("mcpServers") or {}
    if list(servers) != ["luch"]:
        fail("mcp server name")
    luch = servers["luch"]
    if luch.get("type") != "http" or luch.get("url") != MCP_URL:
        fail(f"mcp url {luch!r}")
    if "headers" in luch or "env" in luch or "command" in luch:
        fail("mcp must not embed headers, env, or a command")
    found = sorted(p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md"))
    if found != SKILLS:
        fail(f"skills {found}")
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix.lower() in {".png", ".svg"}:
            continue
        if path.name == "validate-package.py":
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for needle in FORBIDDEN:
            if needle in text:
                fail(f"{path.relative_to(ROOT)} contains {needle}")
    hooks = ROOT / "hooks"
    if hooks.exists():
        fail("hooks are not part of this package")
    print("PASS static package checks")
    print(f"skills={len(found)} mcp={MCP_URL} version={manifest['version']}")


if __name__ == "__main__":
    main()
