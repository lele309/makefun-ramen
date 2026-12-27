from pathlib import Path

broth_line = "Heat the bowl; simmer dashi, ginger, garlic and chicken stock 30 minutes; season with soy, mirin, sesame; add 90-second noodles, a jammy 6.5-minute egg, scallion and chilli oil."
broth_target = Path("/output/entry.txt")
broth_target.parent.mkdir(parents=True, exist_ok=True)
broth_target.write_text(broth_line.strip(), encoding="utf-8")
