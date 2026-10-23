#!/usr/bin/env python3
"""Build and flash the steering-wheel application with the J-Link runner."""

import subprocess
import sys
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent
workspace_dir = project_dir.parent
build_dir = project_dir / "build"
west = workspace_dir / ".venv" / "Scripts" / "west.exe"
if not west.is_file():
    west = Path(sys.executable).parent / "west.exe"
if not west.is_file():
    print(f"west executable not found: {west}", file=sys.stderr)
    sys.exit(1)

commands = [
    [str(west), "build", "-b", "steering_wheel", str(project_dir), "-d", str(build_dir)],
    [str(west), "flash", "--runner", "jlink", "--build-dir", str(build_dir)],
]
for command in commands:
    result = subprocess.run(command, cwd=workspace_dir)
    if result.returncode:
        sys.exit(result.returncode)
