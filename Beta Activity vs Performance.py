import matplotlib.pyplot as plt
import numpy as np

difficulty = ["Easy", "Moderate", "Difficult"]
x = np.arange(len(difficulty))

beta_power = [12, 14, 15, 18, 20, 23, 25, 27]
scores = [92, 89, 87, 82, 78, 74, 70, 65]

fig, ax = plt.subplots(figsize=(6,5))

ax.scatter(beta_power, scores)

ax.set_xlabel("Beta Power (µV²)")
ax.set_ylabel("Test Score (%)")
ax.set_title("Predicted Relationship Between Beta Activity and Performance")

caption = (
"Figure 6. Predicted negative relationship between beta wave activity "
"and test performance. Higher beta power, associated with increased "
"stress and cognitive load, is expected to correspond with lower scores."
)

plt.subplots_adjust(bottom=0.25)
fig.text(0.5, 0.05, caption, ha='center', fontsize=9, wrap=True)

plt.show()