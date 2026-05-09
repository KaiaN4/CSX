import matplotlib.pyplot as plt
import numpy as np

difficulty = ["Easy", "Moderate", "Difficult"]
x = np.arange(len(difficulty))

control_beta = [12, 15, 18]
stress_beta = [14, 19, 27]

fig, ax = plt.subplots(figsize=(7,5))

ax.plot(x, control_beta, marker='o', label="Control")
ax.plot(x, stress_beta, marker='o', label="Stress")

ax.set_xticks(x)
ax.set_xticklabels(difficulty)
ax.set_ylabel("Beta Power (µV²)")
ax.set_xlabel("Test Difficulty")
ax.set_title("Predicted Beta Wave Activity by Condition")
ax.legend()

caption = (
"Figure 4. Predicted beta wave power across increasing test difficulty levels "
"for stress and control conditions. Beta activity is expected to increase with "
"difficulty, with significantly higher levels in the stress condition, "
"especially during the difficult section."
)

plt.subplots_adjust(bottom=0.25)
fig.text(0.5, 0.05, caption, ha='center', fontsize=9, wrap=True)

plt.show()