
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

#parameters
m1 = 1.0
m2 = 1.0
L1 = 1.0
L2 = 1.0
g = 9.81

#sim settings 
dt = 0.005
total_time = 30
steps = int(total_time / dt)

#initialization 
theta1 = np.pi / 2
theta2 = np.pi / 2
omega1 = 0.0
omega2 = 0.0

def equations(state):

    t1, w1, t2, w2 = state
    delta = t1 - t2

    denominator = (
        2*m1 + m2 - m2*np.cos(2*delta)
    )

    alpha1 = (
        -g*(2*m1+m2)*np.sin(t1)
        -m2*g*np.sin(t1-2*t2)
        -2*m2*np.sin(delta)*(
            w2**2*L2 +
            w1**2*L1*np.cos(delta)
        )
    ) / (L1*denominator)

    alpha2 = (
        2*np.sin(delta)*(
            w1**2*L1*(m1+m2)
            +g*(m1+m2)*np.cos(t1)
            +w2**2*L2*m2*np.cos(delta)
        )
    ) / (L2*denominator)

    return np.array([w1, alpha1, w2, alpha2])


#rk4 method 
def rk4(state, dt):

    k1 = equations(state)
    k2 = equations(state + 0.5*dt*k1)
    k3 = equations(state + 0.5*dt*k2)
    k4 = equations(state + dt*k3)

    return state + (dt/6)*(k1+2*k2+2*k3+k4)


#store data 
state = np.array([
    theta1, omega1, theta2, omega2
])

history = []

for i in range(steps):

    history.append(state.copy())
    state = rk4(state, dt)

history = np.array(history)

#angles
theta1 = history[:, 0]
theta2 = history[:, 2]

#make into cartesian coordinate 
x1 = L1*np.sin(theta1)
y1 = -L1*np.cos(theta1)

x2 = x1 + L2*np.sin(theta2)
y2 = y1 - L2*np.cos(theta2)


#animation
fig, ax = plt.subplots(figsize=(7, 7))

ax.set_xlim(-2.2, 2.2)
ax.set_ylim(-2.2, 2.2)
ax.set_aspect("equal")

ax.grid(True)

ax.set_xticks([])
ax.set_yticks([])

ax.set_title("Double Pendulum")

line, = ax.plot([], [], 'o-', lw=3)
trace, = ax.plot([], [], 'r-', alpha=0.5)

trace_x = []
trace_y = []

def update(frame):

    px = [0, x1[frame], x2[frame]]
    py = [0, y1[frame], y2[frame]]

    line.set_data(px, py)

    trace_x.append(x2[frame])
    trace_y.append(y2[frame])

    trace.set_data(trace_x, trace_y)

    return line, trace

ani = FuncAnimation(
    fig,
    update,
    frames=range(0, steps, 4),
    interval=20,
    blit=True
)

plt.show()
