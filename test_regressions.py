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
assert "FAST_DISCOVERY_MODE = True" in MAIN
assert "if CHECK_TWITTER:" in MAIN
assert "VERIFY_ONCHAIN_PRICE and not FAST_DISCOVERY_MODE" in MAIN

BUYER = (ROOT / "buyer.py").read_text(encoding="utf-8")
assert "# Fast-first بعد فحص السعر" in BUYER
assert BUYER.index("drop_info = get_drop_info") < BUYER.index("# Fast-first بعد فحص السعر")
assert "fast_safe_broadcast" in MAIN
assert "🧭 المسار: <b>{attempt_mode_label(result)}</b>" in MAIN
assert 'result["attempt_mode"] = "normal_fallback"' in BUYER
assert "DISCONNECTED_CHAINS" in MAIN
assert "reconnect_disconnected_chains" in MAIN
assert "الشبكات المتصلة" in MAIN
assert "FAST_DISCOVERY_MODE" in MAIN and "سريع (فحص X + فحص السعر)" in MAIN

print("regression checks passed")
