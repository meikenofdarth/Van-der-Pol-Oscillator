# vanderpol_phase.py
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch


# Parameters
h = 0.01     # time step
t_max = 40   # total integration time

# Van der Pol oscillator system
def vdp_rhs(t, y, mu):
    x, v = y
    dxdt = v
    dvdt = mu * (1 - x**2) * v - x
    return np.array([dxdt, dvdt])

def rk4_step(f, t, y, h, mu):
    k1 = f(t, y, mu)
    k2 = f(t + 0.5*h, y + 0.5*h*k1, mu)
    k3 = f(t + 0.5*h, y + 0.5*h*k2, mu)
    k4 = f(t + h, y + h*k3, mu)
    return y + (h/6.0)*(k1 + 2*k2 + 2*k3 + k4)

def integrate_rk4(y0, t0, tmax, h, f, mu):
    steps = int(np.ceil((tmax - t0) / h))
    t_vals = np.linspace(t0, t0 + steps*h, steps+1)
    ys = np.zeros((steps+1, 2))
    ys[0] = y0
    for i in range(steps):
        ys[i+1] = rk4_step(f, t_vals[i], ys[i], h, mu)
    return t_vals, ys

# ---- Main simulation ----
mu_values = [0.1, 0.5, 1, 2]   # four values of mu
initial_conditions = [
    (1.0, 0.0),
    (0.5, 0.5),
    (-2.0, 0.0),
    (0.0, -1.0),
    (2.0, 2.0),
    (-1.5, 1.5),
]

fig, axes = plt.subplots(2, 2, figsize=(12, 10))
axes = axes.flatten()

for ax, mu in zip(axes, mu_values):
    # Vector field grid
    x_min, x_max = -3, 3
    v_min, v_max = -3, 3
    Nx, Nv = 25, 25
    X, V = np.meshgrid(np.linspace(x_min, x_max, Nx),
                       np.linspace(v_min, v_max, Nv))
    U = V
    W = mu*(1 - X**2)*V - X

    # Normalize vectors
    speed = np.sqrt(U**2 + W**2)
    speed[speed == 0] = 1.0
    U /= speed
    W /= speed

    # ax.quiver(X, V, U, W, alpha=0.5, scale=30, width=0.003)

    # Overlay trajectories
    # Overlay trajectories with arrows along them
    colors = plt.cm.plasma(np.linspace(0, 1, len(initial_conditions)))
    for (x0, v0), c in zip(initial_conditions, colors):
        t_vals, ys = integrate_rk4(np.array([x0, v0]), 0.0, t_max, h, vdp_rhs, mu)
        x_traj, v_traj = ys[:,0], ys[:,1]

        # Plot the full trajectory
        ax.plot(x_traj, v_traj, color=c, lw=1.2, 
                label=f"$x_0$={x0:.1f}, $v_0$={v0:.1f}")

        # Add arrows along the trajectory
        n_arrows = 100   # number of arrows to show
        arrow_indices = np.linspace(0, len(x_traj)-2, n_arrows, dtype=int)
        for idx in arrow_indices:
            dx = x_traj[idx+1] - x_traj[idx]
            dv = v_traj[idx+1] - v_traj[idx]
            ax.arrow(x_traj[idx], v_traj[idx], dx, dv,
                    shape="full", lw=0, length_includes_head=True,
                    head_width=0.08, color=c, alpha=0.8)


    ax.set_title(f"Van der Pol Phase Portrait (mu={mu})")
    ax.set_xlabel("x")
    ax.set_ylabel("dx/dt")
    ax.set_xlim(x_min, x_max)
    ax.set_ylim(v_min, v_max)
    ax.grid(True)
    ax.legend(fontsize="small")

plt.tight_layout()
plt.show()
