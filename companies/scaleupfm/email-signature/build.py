#!/usr/bin/env python3
"""Forwarding entry point to the shared signature generator (scripts/email_signature). No brand rules here."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from email_signature.cli import main  # noqa: E402

sys.exit(main(["--brand", "scaleupfm", *sys.argv[1:]]))
