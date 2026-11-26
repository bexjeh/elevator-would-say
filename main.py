import os

line = "I blink 400 times a day. Not once has anyone said bless you."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")
