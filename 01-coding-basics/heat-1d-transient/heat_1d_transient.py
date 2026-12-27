
# -*- coding: utf-8 -*-
"""
Created on Sun Dec 27 15:33:48 2026

@author: Mushabbar Husnian Noor
"""

import numpy as np
import matplotlib.pyplot as plt


L=50; #lenght of the pipe
nx=50; #space descritization
nt=500; #total time

dx=L/nx;  #delta x
dt=0.1; #delta t time

alpha = 5 # Thermal Diffusivity

r = alpha * dt / dx**2;
# T = np.full(nx, 50.0)

print("r =", r)
if r > 0.5: #stability Check
    print("Unstable: reduce dt")

T=np.zeros((nx, nt))

T[0,:]=250;
T[nx-1,:]=5;

for n in range(nt-1):
    for i in range (1, nx-1):
        
        T[i, n+1] = T[i, n] + r * (T[i+1, n] - 2*T[i, n] + T[i-1, n])

x = np.linspace(0, L, nx)
for k in range(0, nt, 10):
    plt.plot(x, T[:, k], color=plt.cm.jet(k/nt))   # inside: adds one curve
plt.xlabel("Length")
plt.ylabel("Temperature")
plt.show() 

t = np.arange(nt) * dt

plt.figure(figsize=(9, 5))
plt.contourf(t, x, T, levels=50, cmap="inferno")
plt.colorbar(label="Temperature")

lines = plt.contour(t, x, T, levels=[25, 50, 100, 150, 200], colors="white", linewidths=0.8)
plt.clabel(lines, fmt="%d")

plt.xlabel("Time")
plt.ylabel("Position along pipe")
plt.title("Heat spreading along the pipe")
plt.show()



