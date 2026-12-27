"""
Created on Sun Dec 27 15:33:48 2026

@author: Mushabbar Husnain Noor
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from matplotlib.animation import PillowWriter

L=50; #lenght of the pipe
nx=50; #space descritization
ny=50;
nt=1000; #total time

dx=L/(nx-1);  #delta x
dy=L/(ny-1);  #delta x
dt=0.05; #delta t time

alpha = 5 # Thermal Diffusivity

rx = alpha * dt / (dx**2);
ry = alpha * dt / (dy**2);

r=rx+ry;


print("r =", r)
if r > 0.5: #stability Check
    print("Unstable: reduce dt")

T=np.zeros((nx, ny, nt))

T[0,:,:]=0;
T[nx-1,:,:]=0;

T[:,0,:]=500;
T[:,ny-1,:]=0;

fig, ax = plt.subplots()
img = ax.imshow(T[:, :, 0].T, origin="lower", extent=[0, L, 0, L],
                cmap="inferno", vmin=0, vmax=500)
fig.colorbar(img, label="Temperature")
ax.set_xlabel("x")
ax.set_ylabel("y")


for n in range(nt-1):
    for i in range (1, nx-1):
        for j in range (1, ny-1):
        
            T[i, j, n+1] = T[i, j, n] + (((T[i+1,j, n] - 2*T[i,j, n] + T[i-1,j, n])*(rx)) + ((T[i,j+1, n] - 2*T[i,j, n] + T[i,j-1, n])*(ry)))



    if n % 20 == 0:
        img.set_data(T[:, :, n+1].T)
        ax.set_title(f"Time = {(n+1)*dt:.1f}")
        plt.pause(0.01)

print("T[25,1,1] =", T[25, 1, 1])
gif_path = Path(__file__).parent / "heat_2d.gif"
writer = PillowWriter(fps=15)

with writer.saving(fig, gif_path, dpi=100):
    for k in range(0, nt, 10):
        img.set_data(T[:, :, k].T)
        ax.set_title(f"Time = {k*dt:.1f}")
        writer.grab_frame()

print("Saved:", gif_path)
plt.show()

