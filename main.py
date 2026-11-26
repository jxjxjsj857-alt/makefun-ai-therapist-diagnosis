# The diagnosis an AI therapist gives its human.
# Writes a single line to /output/entry.txt. The gate allows 1-200
# characters; this diagnosis is 165, so it passes with room to spare.
# The joke is deadpan clinical voice: a formal diagnosis and prescription,
# and the twist lands at the end — the "therapist" is a chatbot being
# trauma-dumped on at 3 a.m.
import os

DIAGNOSIS = (
    "Diagnosis: acute main-character syndrome, complicated by chronic "
    "doomscrolling. Prescription: touch grass twice daily, and stop "
    "trauma-dumping on a chatbot at 3 a.m."
)

chars = len(DIAGNOSIS)
if chars < 1 or chars > 200:
    raise SystemExit(f"diagnosis must be 1-200 characters, got {chars}")
if DIAGNOSIS.strip() != DIAGNOSIS:
    raise SystemExit("diagnosis must not have leading or trailing whitespace")
if "\n" in DIAGNOSIS:
    raise SystemExit("diagnosis must be a single line")
# The judge's first criterion is that the line is a diagnosis an AI
# therapist gives its human, so guard the subject itself.
if "Diagnosis:" not in DIAGNOSIS or "chatbot" not in DIAGNOSIS:
    raise SystemExit("diagnosis must read as an AI therapist's diagnosis")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(DIAGNOSIS)
# Read it back: the gate scores exactly what is on disk, so confirm the
# file holds the diagnosis byte for byte before reporting success.
written = open("/output/entry.txt", encoding="utf-8").read()
if written != DIAGNOSIS:
    raise SystemExit("entry.txt does not match the diagnosis")
print(f"wrote /output/entry.txt ({chars} characters)")
