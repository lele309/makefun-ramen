from pathlib import Path

broth_line = "Simmer pork bones until the broth turns milky, whisk in miso and chili oil, add springy noodles, a jammy egg, scallions, and eat it loud enough to fog your glasses."
broth_path = Path("/output/entry.txt")
broth_path.parent.mkdir(parents=True, exist_ok=True)
broth_path.write_text(broth_line.strip(), encoding="utf-8")
