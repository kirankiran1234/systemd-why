#!/usr/bin/env python3
from __future__ import annotations

import argparse
import subprocess
import sys


def run(cmd: list[str]) -> str:
    r = subprocess.run(cmd, capture_output=True, text=True)
    return (r.stdout or r.stderr).strip()


def main() -> None:
    p = argparse.ArgumentParser(description="Why a systemd unit failed.")
    p.add_argument("unit")
    p.add_argument("--lines", type=int, default=40)
    args = p.parse_args()
    unit = args.unit if args.unit.endswith(".service") else args.unit + ".service"

    print("== systemctl show ==")
    print(run(["systemctl", "show", unit, "-p", "Id,ActiveState,SubState,Result,ExecMainStatus,ExecMainCode,FragmentPath,User"]))
    print("\n== status ==")
    print(run(["systemctl", "status", unit, "--no-pager", "-l"]))
    print(f"\n== journal (last {args.lines}) ==")
    print(run(["journalctl", "-u", unit, "-n", str(args.lines), "--no-pager"]))


if __name__ == "__main__":
    main()
