import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation

# Parameters
dt = 0.1            # time step
v = 2.0             # constant linear velocity
T = 20              # total simulation time (s)
timesteps = int(T / dt)

# Define varying angular speeds (for a curved path)
w_sequence = np.sin(np.linspace(0, 4*np.pi, timesteps)) * 1.0

# State initialization
x, y, theta = 0.0, 0.0, 0.0
states = [(x, y, theta)]

# Simulate motion
for k in range(timesteps - 1):
    w = w_sequence[k]
    x += v * np.cos(theta) * dt
    y += v * np.sin(theta) * dt
    theta += w * dt
    states.append((x, y, theta))

states = np.array(states)

# Visualization
fig, ax = plt.subplots()
ax.set_aspect('equal')
ax.set_xlim(-10, 30)
ax.set_ylim(-20, 20)

# Draw path
path_line, = ax.plot([], [], 'b-', lw=2)

# Draw robot as a rectangle
robot = patches.Rectangle((0,0), 1.0, 0.5, fc='r', ec='k')
ax.add_patch(robot)

def init():
    path_line.set_data([], [])
    robot.set_xy((-0.5, -0.25))  # centered
    return path_line, robot

def update(frame):
    # Path update
    path_line.set_data(states[:frame,0], states[:frame,1])

    # Robot update
    x, y, theta = states[frame]
    # Transformation (rotate + translate)
    trans = plt.matplotlib.transforms.Affine2D().rotate(theta).translate(x,y) + ax.transData
    robot.set_transform(trans)

    return path_line, robot

ani = FuncAnimation(fig, update, frames=timesteps, init_func=init,
                    blit=True, interval=50, repeat=False)

plt.show()