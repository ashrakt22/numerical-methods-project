import math
import matplotlib.pyplot as plt
from differentiation import h_table

# f(x) = sin(x) at x = 1
rows = h_table(math.sin, math.cos, lambda t: -math.sin(t), 1.0)

h = [r[0] for r in rows]
for i, name in [(1, "forward"), (2, "backward"), (3, "central"), (4, "second")]:
    plt.loglog(h, [r[i] for r in rows], "o-", label=name)
plt.xlabel("h")
plt.ylabel("absolute error")
plt.legend()
plt.grid(True)
plt.savefig("task_e_plot.png")
plt.show()