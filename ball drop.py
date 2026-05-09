import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

trail = True

# Ball starts at x = 0, y = 10
x = [0]
y = [10]

# Physics
v = 0        # velocity
a = -9.8     # acceleration (gravity)
dt = 0.1     # time step

def animate(i):
    global v

    plt.cla()

    # x stays the same (straight down)
    x.append(x[-1])

    # acceleration -> velocity -> position
    v = v + a * dt
    y.append(y[-1] + v * dt)

    # trail
    if trail:
        plt.plot(x, y)

    # ball
    plt.plot(x[-1], y[-1], marker="o", markersize=8)

    # display
    plt.axis('equal')
    plt.axis([-5, 5, -5, 12])

fig, ax = plt.subplots()
ani = FuncAnimation(plt.gcf(), animate, interval=100)

plt.show()