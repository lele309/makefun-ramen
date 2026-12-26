import os

TEXT = "Simmer chicken backs with ginger and dashi 45 minutes, season with soy, mirin and sesame oil, boil fresh ramen 90 seconds, top with a 6.5-minute egg, spring onion and chilli oil; warm the bowl first."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
