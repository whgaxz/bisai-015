from pathlib import Path

LINE = "Who touched the thermostat? It's 72 in here. I didn't pay to heat the whole street. Put on a sweater. -Dad".strip()

assert 1 <= len(LINE) <= 160
assert "\n" not in LINE

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
