import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle

# ----- Create smooth heat field -----
n = 900
x = np.linspace(-1.2, 1.2, n)
y = np.linspace(-1.2, 1.2, n)
X, Y = np.meshgrid(x, y)

head = (X**2 + Y**2) <= 1.0

def gauss(x0, y0, sx, sy, amp):
    return amp * np.exp(-(((X - x0) ** 2) / (2 * sx ** 2) + ((Y - y0) ** 2) / (2 * sy ** 2)))

Z = 0.55 + 0.55 * Y
Z += gauss(0.0, 0.78, 0.35, 0.25, 1.00)
Z += gauss(-0.45, 0.25, 0.35, 0.30, 0.25)
Z += gauss(0.45, 0.25, 0.35, 0.30, 0.25)
Z += gauss(0.0, -0.65, 0.55, 0.35, -0.25)

Z = gaussian_filter(Z, sigma=18)

zmin, zmax = np.nanmin(Z[head]), np.nanmax(Z[head])
Zn = (Z - zmin) / (zmax - zmin)
Zn[~head] = np.nan

# ----- Figure layout (auto-manage spacing so labels do not clip) -----
fig = plt.figure(figsize=(9.2, 6.2), dpi=150, constrained_layout=True)
fig.set_constrained_layout_pads(w_pad=0.04, h_pad=0.04, wspace=0.06, hspace=0.06)

gs = fig.add_gridspec(
    nrows=2,
    ncols=2,
    height_ratios=[14, 3],
    width_ratios=[18, 3.6],   # wider colorbar column so tick labels + caption fit
    wspace=0.25,
    hspace=0.10
)

ax = fig.add_subplot(gs[0, 0])
cax = fig.add_subplot(gs[0, 1])
cap_ax = fig.add_subplot(gs[1, :])

im = ax.imshow(
    Zn,
    extent=(x.min(), x.max(), y.min(), y.max()),
    origin="lower",
    cmap="jet",
    vmin=0,
    vmax=1,
    interpolation="bilinear"
)

ax.set_title("Expected Results Heatmap", fontsize=16, pad=12)

# Head outline
ax.add_patch(Circle((0, 0), 1.0, fill=False, edgecolor="black", linewidth=2.2))

ear_fc = "#cfcfcf"

# Ears
ax.add_patch(FancyBboxPatch(
    (-1.12, -0.18), 0.18, 0.36,
    boxstyle="round,pad=0.02,rounding_size=0.07",
    facecolor=ear_fc, edgecolor="black", linewidth=1.6
))
ax.add_patch(FancyBboxPatch(
    (0.94, -0.18), 0.18, 0.36,
    boxstyle="round,pad=0.02,rounding_size=0.07",
    facecolor=ear_fc, edgecolor="black", linewidth=1.6
))

# Nose
ax.add_patch(Polygon(
    [(-0.13, 1.02), (0.13, 1.02), (0.00, 1.17)],
    closed=True, facecolor=ear_fc, edgecolor="black", linewidth=1.6
))

ax.set_xlim(-1.2, 1.2)
ax.set_ylim(-1.2, 1.2)
ax.set_aspect("equal")
ax.axis("off")

# Square border
xmin, xmax = ax.get_xlim()
ymin, ymax = ax.get_ylim()
ax.add_patch(Rectangle(
    (xmin, ymin),
    xmax - xmin,
    ymax - ymin,
    fill=False,
    edgecolor="black",
    linewidth=1.5
))

# ----- Colorbar (make sure full bar + right-side text fits) -----
cbar = fig.colorbar(im, cax=cax)

cbar.ax.yaxis.tick_right()
cbar.ax.yaxis.set_label_position("right")

cbar.set_ticks([0.0, 0.5, 1.0])
cbar.set_ticklabels(["Low", "Moderate", "High"])

# extra padding so tick labels do not get cut off
cbar.ax.tick_params(labelsize=12, pad=10)

# pull label farther inside the figure
cbar.set_label("Beta Activity", rotation=270, fontsize=12, labelpad=18)

# ----- Caption -----
cap_ax.axis("off")

caption = (
    "Figure 3. Predicted EEG beta activity during testing. "
    "Red indicates highest activation in the prefrontal cortex. "
    "Blue indicates lower neural activity."
)

cap_ax.text(
    0.0, 0.75,
    caption,
    ha="left",
    va="top",
    fontsize=14,
    wrap=True,
    transform=cap_ax.transAxes
)

plt.show()

# Poster export
# fig.savefig("Figure3.png", dpi=300, bbox_inches="tight", pad_inches=0.05)