import matplotlib.pyplot as plt

epochs = list(range(1, 11))
kolosis = [83.86, 71.67, 68.12, 64.61, 62.41, 61.19, 60.92, 60.80, 60.70, 60.64]
baseline = [85] * 10  # dashed reference line

plt.figure(figsize=(7,4))
plt.plot(epochs, kolosis, linewidth=2, color='black', label='Kolosis-X')
plt.plot(epochs, baseline, linestyle='--', color='black', label='Baseline GPT')

plt.xlabel('Epochs')
plt.ylabel('Perplexity')
plt.title('Perplexity Curve (Kolosis-X vs Baseline GPT)')
plt.legend()
plt.tight_layout()
plt.savefig('perplexity_curve.png', dpi=300)
# plt.show()