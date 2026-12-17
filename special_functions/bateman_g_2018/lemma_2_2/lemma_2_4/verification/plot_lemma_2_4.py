import numpy as np
import matplotlib.pyplot as plt
from scipy.special import digamma

x = np.linspace(0.1, 10, 500)

h_values = [0.25, 0.5, 1.0, 1.5, 1.9]

plt.figure(figsize=(10, 6))

for h in h_values:
    G = digamma((x + h) / 2) - digamma(x / 2)
    plt.plot(x, G, label=f"h = {h}")

plt.xlabel("x")
plt.ylabel(r"$G_h(x)$")
plt.title("Generalized Bateman G-function — Lemma 2.4")
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig(
    "lemma_2_4/plots/lemma_2_4_generalized_bateman.png",
    dpi=300
)

plt.show()
