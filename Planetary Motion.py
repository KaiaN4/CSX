import math
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

#Initial conditions
G = 6.67e-11

massh = 1.99e30          #star mass (kg)
massp = 5.97e24          #planet 1 mass (kg)
massp2 = 6.39e23         #planet 2 mass (kg)

dt = 100                 #each step
steps = int(1.05e6)

#Initial distances from the star
au = 1.50e11
r1 = 1.00 * au
r2 = 1.52 * au

#Initial positions
xs, ys = 0.0, 0.0
x1, y1 = r1, 0.0
x2, y2 = -r2, 0.0

#Initial velocities 
v1 = math.sqrt(G * massh / r1)
v2 = math.sqrt(G * massh / r2)

vx1, vy1 = 0.0, 1.0 * v1
vx2, vy2 = 0.0, -1.0 * v2

#Momentum
vxs = -(massp * vx1 + massp2 * vx2) / massh
vys = -(massp * vy1 + massp2 * vy2) / massh


#Acceleration
def accel_from(xi, yi, xj, yj, mj):
    dx = xj - xi
    dy = yj - yi
    r2 = dx*dx + dy*dy
    if r2 == 0:
        return 0.0, 0.0
    r = math.sqrt(r2)
    r3 = r2 * r
    ax = G * mj * dx / r3
    ay = G * mj * dy / r3
    return ax, ay

#Plotting
tlist = [0.0]

xslist, yslist = [xs], [ys]
x1list, y1list = [x1], [y1]
x2list, y2list = [x2], [y2]

vx1list, vy1list = [vx1], [vy1]
vx2list, vy2list = [vx2], [vy2]
vxslist, vyslist = [vxs], [vys]


#Simulation
for i in range(steps):
    # Star acceleration from both planets
    axs1, ays1 = accel_from(xs, ys, x1, y1, massp)
    axs2, ays2 = accel_from(xs, ys, x2, y2, massp2)
    axs = axs1 + axs2
    ays = ays1 + ays2

    # Planet 1 acceleration from star and planet 2
    a1s_x, a1s_y = accel_from(x1, y1, xs, ys, massh)
    a12_x, a12_y = accel_from(x1, y1, x2, y2, massp2)
    ax1 = a1s_x + a12_x
    ay1 = a1s_y + a12_y

    # Planet 2 acceleration from star and planet 1
    a2s_x, a2s_y = accel_from(x2, y2, xs, ys, massh)
    a21_x, a21_y = accel_from(x2, y2, x1, y1, massp)
    ax2 = a2s_x + a21_x
    ay2 = a2s_y + a21_y

    #Updated velocities
    vxs += axs * dt
    vys += ays * dt

    vx1 += ax1 * dt
    vy1 += ay1 * dt

    vx2 += ax2 * dt
    vy2 += ay2 * dt

    #Updated positions
    xs += vxs * dt
    ys += vys * dt

    x1 += vx1 * dt
    y1 += vy1 * dt

    x2 += vx2 * dt
    y2 += vy2 * dt

    #Store the new values
    tlist.append((i + 1) * dt)

    xslist.append(xs); yslist.append(ys)
    x1list.append(x1); y1list.append(y1)
    x2list.append(x2); y2list.append(y2)

    vxslist.append(vxs); vyslist.append(vys)
    vx1list.append(vx1); vy1list.append(vy1)
    vx2list.append(vx2); vy2list.append(vy2)


# Eccentricity estimate for planet 1 relative to star
r_list = [math.sqrt((x1list[i]-xslist[i])**2 + (y1list[i]-yslist[i])**2)
          for i in range(len(x1list))]

r_min = min(r_list)
r_max = max(r_list)
eccentricity = (r_max - r_min) / (r_max + r_min)

print("Planet 1:")
print("Smallest separation (m):", r_min)
print("Largest separation (m):", r_max)
print("Eccentricity:", eccentricity)


# Kepler's 2nd Law for planet 1
# dA/dt = 1/2 |r x v|
areal_list = []
for i in range(len(tlist)):
    dx = x1list[i] - xslist[i]
    dy = y1list[i] - yslist[i]
    dvx = vx1list[i] - vxslist[i]
    dvy = vy1list[i] - vyslist[i]
    areal = 0.5 * abs(dx*dvy - dy*dvx)
    areal_list.append(areal)

print("Areal velocity (Planet 1):")
print("Average:", sum(areal_list)/len(areal_list))
print("Min:", min(areal_list))
print("Max:", max(areal_list))


# Animation
fig, ax = plt.subplots()
ax.set_title("Planetary Motion with 2 Planets")
ax.set_xlabel("x (m)")
ax.set_ylabel("y (m)")
ax.axis("equal")

R = 3.0e11
ax.set_xlim(-R, R)
ax.set_ylim(-R, R)
ax.set_aspect("equal", adjustable="box")

#Planets and trails
stardot, = ax.plot([], [], marker="o")
p1dot,   = ax.plot([], [], marker="o")
p2dot,   = ax.plot([], [], marker="o")
p1trail, = ax.plot([], [])
p2trail, = ax.plot([], [])

#Time text
time_text = ax.text(0.02, 0.95, "", transform=ax.transAxes)

def initial():
    stardot.set_data([], [])
    p1dot.set_data([], [])
    p2dot.set_data([], [])
    p1trail.set_data([], [])
    p2trail.set_data([], [])
    time_text.set_text("")
    return stardot, p1dot, p2dot, p1trail, p2trail, time_text

def update(frame):
    stardot.set_data([xslist[frame]], [yslist[frame]])
    p1dot.set_data([x1list[frame]], [y1list[frame]])
    p2dot.set_data([x2list[frame]], [y2list[frame]])

    p1trail.set_data(x1list[:frame+1], y1list[:frame+1])
    p2trail.set_data(x2list[:frame+1], y2list[:frame+1])

    days = tlist[frame] / (60*60*24)
    time_text.set_text(f"Time: {days:.2f} days")

    return stardot, p1dot, p2dot, p1trail, p2trail, time_text

skip = 1000
ani = FuncAnimation(
    fig,
    update,
    frames=range(0, len(tlist), skip),
    init_func=initial,
    interval=5,
    blit=True
)

plt.show()