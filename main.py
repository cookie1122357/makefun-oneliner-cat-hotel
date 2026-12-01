import os

# One line: a cat reviews its human as a hotel stay — food, bed, staff, service.
LINE = "Food: 3/5, served late. Bed: stolen nightly. Staff: one overworked human who opens doors on command. Would not rebook — already live here."

def main():
    text = LINE.strip()
    if not text or len(text) > 159:
        raise ValueError("entry must be 1-159 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
