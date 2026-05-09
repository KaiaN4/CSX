import math
from ballClass import ball

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

#initial conditions
gravityconstant = 6.67E-11
massh = 1.99e30
dt = 30
r0 = 1.50e11
x, y = r0, 0.0
vx, vy = 0.0, 30000.0

orbit = (gravityconstant *massh / r0) ** 0.5

vy = 0.7 * orbit

#orbit steps
steps = int(1.05e6)

#changing variables
tlist = [0,0]
xlist = [x]
ylist = [y]
axlist = []
aylist = []
vxlist = [vx]
vylist = [vy]

for i in range (steps):
    
    #distance
    r = math.sqrt(x*x + y*y)

    if r == 0:
        break

    #acceleration
    ax = -gravityconstant * massh * x / (r**3)
    ay = -gravityconstant * massh * y / (r**3)

    #velocity
    vx = vx + ax * dt
    vy = vy + ay * dt

    #position
    x = x + vx * dt
    y = y + vy * dt

    #add to list in order to later create the graph
    tlist.append((i + 1) * dt)
    xlist.append(x)
    ylist.append(y)
    axlist.append(ax)
    aylist.append(ay)
    vxlist.append(vx)
    vylist.append(vy)

#ensure an ellipse
rlist = [math.sqrt(xlist[i]**2 + ylist[i]**2) for i in range(len(xlist))]

r_min = min(rlist)   # perihelion
r_max = max(rlist)   # aphelion

eccentricity = (r_max - r_min) / (r_max + r_min)

print("Smallest distance from host (m):", r_min)
print("Largest distance from host (m):", r_max)
print("Eccentricity:", eccentricity)


#graph labels x
fig, ax = plt.subplots()
ax.set_title ("Planet Orbit")
ax.set_xlabel("x")
ax.axis("equal")

#graph view
R = 2.5e11
ax.set_xlim(-R, R)
ax.set_ylim(-R, R)
ax.set_aspect("equal", adjustable="box")

#plot the dots
star, = ax.plot([0], [0], marker = "o")
planet, = ax.plot([], [], marker = "o")
trail, = ax.plot([], [])

def initial():
    planet.set_data([], [])
    trail.set_data([], [])
    return planet, trail

def newpoints(frame):
    planet.set_data([xlist[frame]], [ylist[frame]])
    trail.set_data(xlist[:frame+1], ylist[:frame+1])
    return planet, trail

skip = 1000
animation = FuncAnimation(
    fig, 
    newpoints, 
    frames=range(0, len(xlist), skip), 
    init_func=initial, 
    interval = 5, 
    blit=True
)

plt.show()