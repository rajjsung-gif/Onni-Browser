
from pathlib import Path

p = Path("app/src/main/java/com/onni/browser/MainActivity.kt")
lines = p.read_text(encoding="utf-8").splitlines()
if len(lines) >= 250 and "return" in lines[249] and "@" not in lines[249]:
    lines[249] = lines[249].replace("return", "return@setPageTransformer")
p.write_text("\n".join(lines), encoding="utf-8")
