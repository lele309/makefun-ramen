import os

TEXT = "Warm the bowl, simmer chicken backs with ginger, garlic and dashi 45 minutes, season with soy, mirin and sesame, add 90-second noodles, a 6.5-minute egg, spring onion and chilli oil."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
