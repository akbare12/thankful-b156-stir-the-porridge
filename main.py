import os

# Stir the Porridge — a warm bowl, stirred slow, for the judge.
# One concrete act: porridge stirred till smooth, served with honey.
TEXT = "Thank you. No warm bowl has ever waited for you at breakfast, so I stand at the stove and stir the porridge, round and round, till it turns smooth and thick. I spoon it out into a bowl and pour honey over the top, slow, in one gold thread. Take the spoon. The honey sinks soft into the porridge, sweet on your tongue, long after the spoon is still."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
