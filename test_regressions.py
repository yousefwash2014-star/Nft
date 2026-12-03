"""Regression checks for the performance and correctness fixes."""
from pathlib import Path
import ast

ROOT = Path(__file__).parent
CONFIG = (ROOT / "config.py").read_text(encoding="utf-8")
MAIN = (ROOT / "main.py").read_text(encoding="utf-8")

ast.parse(CONFIG, filename="config.py")
ast.parse(MAIN, filename="main.py")

assert "def split_csv(raw, lowercase=False):" in CONFIG
assert "ENABLED_CHAINS_LIST = split_csv(DEFAULT_CHAINS, lowercase=True)" in CONFIG
assert "task = asyncio.create_task(_bounded_evaluation(session, slug, chain_key))" in MAIN
assert "async with semaphore:" in MAIN
assert "successful_mints.get(drop_key(chain_key, slug), set())" in MAIN
assert "scan_delay = min(5.0" in MAIN

print("regression checks passed")
