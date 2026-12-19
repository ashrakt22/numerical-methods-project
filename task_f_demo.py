import csv
import math
import matplotlib.pyplot as plt
from integration import trapz, simpson

x, y = [], []
with open("data.csv", newline="") as f:
    for row in csv.DictReader(f):
        x.append(float(row["time_min"]))
        if row["temp_c"] == "":
            y.append(None)
        else:
            y.append(float(row["temp_c"]))

for i in range(len(y)):
    if y[i] is None:
        y[i] = y[i - 1] + (y[i + 1] - y[i - 1]) / 2
print("filled t = 25 with", round(y[25], 2))


def exact(T):
    return 25 * T + 150 * (math.exp(-T / 30) - 1)


def model(t):
    return 20 + 5 * (1 - math.exp(-t / 30))


x48, y48 = x[:49], y[:49]
I_trap = trapz(x48, y48)
I_simp = simpson(x48, y48)
print("t = 0 to 48 (48 intervals)")
print("trapz   :", round(I_trap, 2), "C.min  error", round(abs(I_trap - exact(48)), 2))
print("simpson :", round(I_simp, 2), "C.min  error", round(abs(I_simp - exact(48)), 2))
print("exact   :", round(exact(48), 2), "C.min")
print("mean temperature:", round(I_simp / 48, 2), "C")
print("in C.s  :", round(I_simp * 60, 1))

full = simpson(x48, y48) + trapz(x[48:], y[48:])
print("t = 0 to 49 (simpson + last trapezoid):", round(full, 2), "C.min  exact", round(exact(49), 2))

try:
    simpson(x, y)
except ValueError as e:
    print("simpson on all 50 points rejected:", e)

print()
print("h   trapz(model) simpson(model) trapz(data) simpson(data)")
rows = []
for h in [1, 2, 4]:
    xs = x48[::h]
    ym = [model(t) for t in xs]
    yd = y48[::h]
    row = (h,
           abs(trapz(xs, ym) - exact(48)),
           abs(simpson(xs, ym) - exact(48)),
           abs(trapz(xs, yd) - exact(48)),
           abs(simpson(xs, yd) - exact(48)))
    rows.append(row)
    print("%-3d %-12.2e %-14.2e %-12.4f %-12.4f" % row)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2))
ax1.plot(x48, y48, "o-", markersize=3)
ax1.fill_between(x48, y48, 19, alpha=0.3)
ax1.set_xlabel("time (min)")
ax1.set_ylabel("temperature (C)")
ax1.set_title("Area = %.1f C.min" % I_simp)
hs = [r[0] for r in rows]
ax2.loglog(hs, [r[1] for r in rows], "o-", label="trapz")
ax2.loglog(hs, [max(r[2], 1e-12) for r in rows], "o-", label="simpson")
ax2.set_xlabel("h (min)")
ax2.set_ylabel("absolute error (C.min)")
ax2.set_title("Error vs h (smooth model)")
ax2.legend()
ax2.grid(True)
fig.tight_layout()
fig.savefig("task_f_plot.png", dpi=150)
