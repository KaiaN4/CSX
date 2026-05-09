import matplotlib.pyplot as plt
import numpy as np

difficulty = ["Easy", "Moderate", "Difficult"]
x = np.arange(len(difficulty))


control_scores = [90, 85, 80]
stress_scores = [88, 78, 65]

fig, ax = plt.subplots(figsize=(7,5))

ax.plot(x, control_scores, marker='o', label="Control")
ax.plot(x, stress_scores, marker='o', label="Stress")

ax.set_xticks(x)
ax.set_xticklabels(difficulty)
ax.set_ylabel("Test Score (%)")
ax.set_xlabel("Test Difficulty")
ax.set_title("Predicted Test Performance by Condition")
ax.legend()

caption = (
"Figure 5. Predicted test performance across increasing difficulty levels "
"for stress and control groups. Performance is expected to decline as "
"difficulty increases, with a larger decrease observed in the stress condition."
)

plt.subplots_adjust(bottom=0.25)
fig.text(0.5, 0.05, caption, ha='center', fontsize=9, wrap=True)

plt.show()