# -*- coding: utf-8 -*-
"""
Created on Sun Dec 27 22:16:10 2026

@author: Mushabbar Husnain Noor
"""

import numpy as np
import matplotlib.pyplot as plt



theta = np.radians(45) #initial angle
nt=500; #totl time
dt=0.01; #time
Cd=0.4; #drag coefficients
rho=1.225; #density
A=0.2; #area
g=9.8;  #gravitaional acceleration
m=5; #mass
M=rho/(2*m);

X=np.zeros((nt))
Y=np.zeros((nt))
V=np.zeros((nt))
Vx=np.zeros((nt))
Vy=np.zeros((nt))


V[0]=25;

Vx[0]=V[0]*np.cos(theta);
Vy[0]=V[0]*np.sin(theta);

X[0]=0;
Y[0]=0;



for i in range(nt-1):
    
    speed = np.sqrt(Vx[i]**2 + Vy[i]**2)

    X[i+1]  = X[i] + dt * Vx[i]
    Y[i+1]  = Y[i] + dt * Vy[i]
    Vx[i+1] = Vx[i] + dt * (-M*Cd*A * speed * Vx[i])
    Vy[i+1] = Vy[i] + dt * (-g-M*Cd*A * speed * Vy[i])
    



t = np.arange(nt) * dt
X_exact = 25*np.cos(theta)*t
Y_exact = 25*np.sin(theta)*t - 0.5*g*t**2

j = np.where(Y[1:] < 0)[0][0] + 1      # first point below the ground
Vend = np.sqrt(Vx[j-1]**2 + Vy[j-1]**2)
print("Landing time:", t[j-1])
print("Landing x:", X[j-1])
print("Landing speed:", Vend)

plt.plot(X, Y, label="My solver")
plt.plot(X_exact, Y_exact, "k--", label="Exact, no drag")
plt.ylim(0, 20)
plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.legend()
plt.show()
    
    







