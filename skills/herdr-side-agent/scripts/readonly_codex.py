"""Launch a Herdr child Codex with read-only tools and a parent-only report channel."""

import json
import os
import re
from pathlib import Path
import shutil
import subprocess
import sys

REPORT_SERVER = str(Path(__file__).with_name("report_to_parent.py").resolve())


def find_program(name):
    path = shutil.which(name)
    if not path:
        raise SystemExit(f"{name} is missing from PATH")
    return os.path.abspath(path)


def launch():
    hc = find_program("hc")
    codex = find_program("codex")
    server = "mcp_servers.herdr_report."
    command = [codex, "--no-daemon", "-s", "read-only", "-a", "never",
               "--disable", "apps", "--disable", "plugins", "--disable", "multi_agent",
               "--disable", "multi_agent_v2"]
    def configured_servers():
        return json.loads(subprocess.check_output([*command, "mcp", "list", "--json"], text=True))

    existing = configured_servers()
    for entry in existing:
        if entry["enabled"] and entry["name"] != "herdr_report":
            name = entry["name"]
            if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
                raise SystemExit(f"Cannot override MCP server name securely: {name!r}")
            command.extend(["-c", f"mcp_servers.{name}.enabled=false"])
    settings = {
        "enabled": True,
        "command": sys.executable,
        "args": ["-I", REPORT_SERVER, "--hc", hc],
        "env_vars": [key for key in ("HC_TERMINAL_ID", "HC_TERMINAL_SOCKET", "HC_SCOPE",
                                     "HERDR_CORE_HOME", "XDG_RUNTIME_DIR") if key in os.environ],
        "enabled_tools": ["send_report"],
        "tool_timeout_sec": 100,
    }
    for key, value in settings.items():
        command.extend(["-c", server + key + "=" + json.dumps(value, ensure_ascii=False)])
    enabled = {entry["name"] for entry in configured_servers() if entry["enabled"]}
    if enabled != {"herdr_report"}:
        raise SystemExit(f"Unexpected enabled MCP servers: {sorted(enabled)}")
    os.execv(codex, command)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--serve"] and len(sys.argv) == 4:
        # Previously launched sessions may restart their original MCP command.
        os.execv(sys.executable, [sys.executable, "-I", REPORT_SERVER, "--hc", sys.argv[2],
                                  "--expected-parent", sys.argv[3]])
    elif len(sys.argv) == 1:
        launch()
    else:
        raise SystemExit("Expected no arguments for a read-only Codex launch")
