#!/usr/bin/env python3
"""Render resume markdown to DOCX and HTML with stable side-by-side outputs."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def run(cmd: list[str]) -> None:
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        sys.stderr.write(result.stderr or f"Command failed: {' '.join(cmd)}\n")
        raise SystemExit(result.returncode)


def main() -> int:
    parser = argparse.ArgumentParser(description="Render resume markdown to DOCX and HTML.")
    parser.add_argument("markdown", help="Absolute or relative path to the markdown resume file")
    parser.add_argument("--css", help="Optional CSS file for HTML export")
    args = parser.parse_args()

    if shutil.which("pandoc") is None:
        sys.stderr.write("pandoc is required but was not found in PATH.\n")
        return 1

    md_path = Path(args.markdown).expanduser().resolve()
    if not md_path.exists():
        sys.stderr.write(f"Markdown file not found: {md_path}\n")
        return 1
    if md_path.suffix.lower() != ".md":
        sys.stderr.write("Input must be a .md file.\n")
        return 1

    css_path = None
    if args.css:
        css_path = Path(args.css).expanduser().resolve()
        if not css_path.exists():
            sys.stderr.write(f"CSS file not found: {css_path}\n")
            return 1

    docx_path = md_path.with_suffix(".docx")
    html_path = md_path.with_suffix(".html")

    run(["pandoc", str(md_path), "-o", str(docx_path)])

    html_cmd = ["pandoc", str(md_path), "-s", "-o", str(html_path)]
    if css_path is not None:
        html_cmd[3:3] = ["-c", str(css_path)]
    run(html_cmd)

    print(docx_path)
    print(html_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
