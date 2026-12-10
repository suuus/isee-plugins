#!/usr/bin/env python3
"""Check availability and health of the complete ISEE toolchain."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path


TOOLS = ("adrp", "asrp", "aerp", "isee")
REPAIR = "python scripts/install_clis.py --repair"


def main() -> None:
    results = []
    healthy = True
    for tool in TOOLS:
        path = shutil.which(tool)
        if not path:
            healthy = False
            results.append({"tool": tool, "available": False, "hint": f"install with {REPAIR}"})
            continue
        try:
            process = subprocess.run(
                [path, "--version"], capture_output=True, text=True, check=False, timeout=20
            )
            returncode, output = process.returncode, (process.stdout or process.stderr).strip()
        except (OSError, subprocess.TimeoutExpired) as exc:
            returncode, output = -1, str(exc)
        result = {
            "tool": tool,
            "available": True,
            "path": path,
            "resolved_path": str(Path(path).resolve()),
            "healthy": returncode == 0,
        }
        if returncode == 0:
            result["version"] = output
        else:
            healthy = False
            # A negative code or 134 usually means the venv's Python was removed by an upgrade.
            result["error"] = output.splitlines()[0] if output else f"exit {returncode}"
            result["hint"] = (
                f"the command is installed but cannot run; rebuild it with {REPAIR}. "
                "Until then the ISEE Copilot hooks stay inactive and normal permission prompts apply."
            )
        results.append(result)
    print(json.dumps({"healthy": healthy, "tools": results}, indent=2))
    raise SystemExit(0 if healthy else 1)


if __name__ == "__main__":
    main()
