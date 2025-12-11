import matplotlib.pyplot as plt
import matplotlib as mpl

# --- NeurIPS-style settings ---
mpl.rcParams['figure.dpi'] = 300
mpl.rcParams['axes.spines.top'] = False
mpl.rcParams['axes.spines.right'] = False
mpl.rcParams['axes.linewidth'] = 0.8
mpl.rcParams['lines.linewidth'] = 1.4
mpl.rcParams['font.size'] = 11
mpl.rcParams['axes.labelsize'] = 11
mpl.rcParams['xtick.labelsize'] = 10
mpl.rcParams['ytick.labelsize'] = 10
mpl.rcParams['legend.fontsize'] = 10

plt.style.use('grayscale')

# --- Data (entropy per epoch) ---
epochs = list(range(1, 11))
entropy = [1.21, 1.16, 1.12, 1.06, 1.00, 0.95, 0.88, 0.83, 0.82, 0.82]

# --- Plot ---
plt.figure(figsize=(6, 3.6))
plt.plot(epochs, entropy, marker='o', markersize=4, label='Router Entropy')

# optional horizontal guide (e.g., baseline desired entropy)
plt.axhline(0.5, linestyle=':', linewidth=0.8, alpha=0.7)  # abort threshold visual aid

plt.xlabel('Epoch')
plt.ylabel('Router Entropy (nats)')
plt.title('Router Entropy over Training')

plt.xlim(1, 10)
plt.ylim(min(entropy) - 0.05, max(entropy) + 0.05)

plt.tight_layout()
plt.legend(frameon=False)
plt.savefig('stream_entropy.png', dpi=300, bbox_inches='tight')
plt.show()
