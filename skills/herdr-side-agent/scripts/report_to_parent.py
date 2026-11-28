"""A stdio MCP tool for sending a task result to the calling Herdr agent's parent."""

import argparse
import json
import os
import shutil
import subprocess
import unicodedata

from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations


def parent_address(hc):
    child = os.environ["HC_TERMINAL_ID"]
    record = json.loads(subprocess.check_output([hc, "get", child], text=True))
    if record["address"] != child or not record.get("parent"):
        raise SystemExit("Launch this helper through hc run from the parent terminal.")
    return record["parent"]


def serve(hc, expected_parent=None):
    parent = parent_address(hc)
    if expected_parent is not None and parent != expected_parent:
        raise SystemExit("Herdr parent identity changed")
    server = FastMCP("herdr_report")

    @server.tool(annotations=ToolAnnotations(destructiveHint=False, openWorldHint=False))
    def send_report(report: str) -> str:
        """Send this agent's task result or blocker to its Herdr parent in one line."""
        if not report.strip() or len(report) > 4000 or any(
            unicodedata.category(ch) in {"Cc", "Zp", "Zl"} for ch in report
        ):
            raise ValueError("Supply 1–4000 characters on one line")
        result = subprocess.run(
            [hc, "send", "--json", "--", parent, "任务回报 " + report],
            capture_output=True, text=True, timeout=90,
        )
        if result.returncode:
            raise RuntimeError(result.stderr.strip() or result.stdout.strip())
        return result.stdout.strip()

    server.run()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hc", default=shutil.which("hc"))
    parser.add_argument("--expected-parent")
    args = parser.parse_args()
    if not args.hc:
        parser.error("hc must be on PATH or supplied via --hc")
    serve(args.hc, args.expected_parent)
