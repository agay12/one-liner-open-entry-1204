import os
d = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(d, exist_ok=True)
entry = "My productivity system is three apps whose main job is reminding me to open the other two."
assert 1 <= len(entry) <= 280, len(entry)
with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
print(len(entry))
