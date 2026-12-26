from pathlib import Path

p = Path("app/src/main/java/com/onni/browser/MainActivity.kt")
lines = p.read_text(encoding="utf-8").splitlines()
print("LINE 250 WAS:", lines[249])
lines[249] = "                // skipped invalid return"
p.write_text("\n".join(lines), encoding="utf-8")
