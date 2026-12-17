import csv
import math
import random

random.seed(42)  # نفس الأرقام كل مرة (reproducible)


def reference_temp(t):
    """Reference (true) temperature in °C at minute t."""
    return 20 + 5 * (1 - math.exp(-t / 30))


rows = []
for t in range(50):  # 50 readings, step = 1 minute
    ref = reference_temp(t)
    note = ""
    if t == 10:
        value = ref * 1.04          # reading with known 4% error
        note = "known_error_4pct"
    elif t == 25:
        value = None                # missing value
        note = "missing"
    else:
        value = ref * (1 + random.gauss(0, 0.02))  # ~2% noise
    rows.append((t, value, ref, note))

# 1) raw copy, saved BEFORE cleaning
with open("data_raw.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["time_min", "temp_c", "reference_temp_c", "note"])
    for t, v, ref, note in rows:
        w.writerow([t, "" if v is None else v, ref, note])

# 2) cleaned copy: round to 2 decimals, missing value stays blank
with open("data.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["time_min", "temp_c", "reference_temp_c", "note"])
    for t, v, ref, note in rows:
        w.writerow([t, "" if v is None else round(v, 2), round(ref, 2), note])

print("done: data_raw.csv and data.csv created")