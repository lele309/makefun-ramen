from pathlib import Path

LINE = "Warm the bowl, simmer chicken backs with ginger, garlic and dashi 45 minutes, season with soy, mirin and sesame, add 90-second noodles, a 6.5-minute egg, spring onion and chilli oil."

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE.strip(), encoding="utf-8")
