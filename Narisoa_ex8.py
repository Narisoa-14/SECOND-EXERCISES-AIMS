import numpy as np
import matplotlib.pyplot as plt

L = 1000
dx = 0.5
dt = 0.5
Phi = 1.0

Nx = int(L/dx)
Nt = int(2000/dt)

x = np.arange(0, L, dx)

phi_now = np.zeros(Nx)
u_now = np.zeros(Nx)

phi_now[(x >= 400) & (x < 600)] = np.sin((x[(x >= 400) & (x < 600)] - 400) / 200 * np.pi) ** 2

phi_old = phi_now.copy()
u_old = u_now.copy()

u_new = np.zeros(Nx)
phi_new = np.zeros(Nx)

jp = np.arange(1, Nx+1) % Nx
jm = np.arange(-1, Nx-1) % Nx

u_new = u_old - 0.5 * (dt/dx) * (phi_old[jp] - phi_old[jm])
phi_new = phi_old - 0.5 * Phi * (dt/dx) * (u_old[jp] - u_old[jm])

u_now = u_new.copy()
phi_now = phi_new.copy()

plt.figure(figsize=(14, 6))

for n in range(Nt):
    u_new = u_old - (dt/dx) * (phi_now[jp] - phi_now[jm])
    phi_new = phi_old - Phi * (dt/dx) * (u_now[jp] - u_now[jm])

    u_old = u_now.copy()
    u_now = u_new.copy()
    phi_old = phi_now.copy()
    phi_now = phi_new.copy()

    t = n * dt

    if abs(t % 200) < dt:
        plt.subplot(1, 2, 1)
        plt.plot(x, phi_now, label=f't = {int(t)} s')
        plt.title('Evolution of phi')
        plt.xlabel('x (m)')
        plt.ylabel('phi')
        plt.grid(True)
        plt.legend()

        plt.subplot(1, 2, 2)
        plt.plot(x, u_now, label=f't = {int(t)} s')
        plt.title('Evolution of u')
        plt.xlabel('x (m)')
        plt.ylabel('u')
        plt.grid(True)
        plt.legend()

plt.tight_layout()
plt.show()