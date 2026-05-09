import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(10,6))

ax.set_xlim(0, 10)
ax.set_ylim(0, 10)

# Remove axes
ax.axis("off")

# --- Left side: Current Model ---
ax.text(2.5, 9, "Current Testing Model", ha="center", fontsize=13, weight="bold")

ax.text(2.5, 7.5, "Loud Environment\nTime Pressure", ha="center",
        bbox=dict(boxstyle="round", fc="white", ec="black"))

ax.text(2.5, 5.5, "Increased Beta Activity\n(Amygdala Activation)", ha="center",
        bbox=dict(boxstyle="round", fc="white", ec="black"))

ax.text(2.5, 3.5, "Reduced Executive Function\n(Prefrontal Cortex)", ha="center",
        bbox=dict(boxstyle="round", fc="white", ec="black"))

ax.text(2.5, 1.5, "Lower Test Performance", ha="center",
        bbox=dict(boxstyle="round", fc="white", ec="black"))

ax.annotate("", xy=(2.5,7), xytext=(2.5,6))
ax.annotate("", xy=(2.5,5), xytext=(2.5,4))
ax.annotate("", xy=(2.5,3), xytext=(2.5,2))

# --- Right side: Improved Model ---
ax.text(7.5, 9, "Improved Testing Model", ha="center", fontsize=13, weight="bold")

ax.text(7.5, 7.5, "Quiet Environment\nStructured Breaks", ha="center",
        bbox=dict(boxstyle="round", fc="white", ec="black"))

ax.text(7.5, 5.5, "Reduced Beta Activity\n(Regulated Stress Response)", ha="center",
        bbox=dict(boxstyle="round", fc="white", ec="black"))

ax.text(7.5, 3.5, "Improved Executive Function\n(Prefrontal Cortex Stability)", ha="center",
        bbox=dict(boxstyle="round", fc="white", ec="black"))

ax.text(7.5, 1.5, "Higher Test Performance", ha="center",
        bbox=dict(boxstyle="round", fc="white", ec="black"))

ax.annotate("", xy=(7.5,7), xytext=(7.5,6))
ax.annotate("", xy=(7.5,5), xytext=(7.5,4))
ax.annotate("", xy=(7.5,3), xytext=(7.5,2))

# Caption
caption = (
"Figure X. Proposed intervention model illustrating how reducing environmental stressors "
"during testing may decrease beta wave activity, stabilize prefrontal cortex function, "
"and improve academic performance outcomes."
)

plt.subplots_adjust(bottom=0.20)
fig.text(0.5, 0.05, caption, ha="center", fontsize=10, wrap=True)

plt.show()