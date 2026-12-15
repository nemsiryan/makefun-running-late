"""Write and print the running-late entry."""

from pathlib import Path


message = "Sorry I'm late - my GPS rerouted me through a wedding procession and I had to applaud for two full songs."
output_path = Path("/output/entry.txt")

try:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(message, encoding="utf-8")
except OSError:
    Path("entry.txt").write_text(message, encoding="utf-8")

print(message)
