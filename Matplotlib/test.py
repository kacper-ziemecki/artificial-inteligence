import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random

x = []
y = []

fig, ax = plt.subplots()
line, = ax.plot([], [])

def update(frame):
    x.append(frame)
    y.append(random.randint(0,10))

    line.set_data(x, y)
    ax.relim()
    ax.autoscale_view()

    return line,

ani = FuncAnimation(fig, update, interval=500, frames=1000)

plt.display(fig)