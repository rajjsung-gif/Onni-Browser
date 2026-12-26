from pathlib import Path
import re

p = Path("app/src/main/java/com/onni/browser/MainActivity.kt")
lines = p.read_text(encoding="utf-8").splitlines()
if len(lines) >= 250:
    label = "setPageTransformer"
    for j in range(249, max(-1, 215), -1):
        m = re.search(r"\b(setPageTransformer|post|runOnUiThread|setOnTouchListener|apply|let|also|run)\s*\{", lines[j])
        if m:
            label = m.group(1)
            break
    lines[249] = re.sub(r"\breturn(@\w+)?\b", f"return@{label}", lines[249])
p.write_text("\n".join(lines), encoding="utf-8")
