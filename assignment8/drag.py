import numpy as np
from matplotlib import pyplot as plt

#Code for solving ODEs
tmin = 0
tmax = 100

h = 0.1 #dt = 0.1s
m = 70 #kilograms
P = 400 #Watts
v0 = 4 #m/s
g = -9.8 #m/s^2

#drag force stuff
rho = 1 #kg/m^3
A = 0.33 #m^2
Cd = 0.9 #drag coeffcient
eta = 2 * 10 ** (-5) #pascal seconds, air
height = 2

c1 = -(eta)*A / height
c2 = -(1/2)*rho*A*Cd

#gravity
Fg=m*g
theta = 5.71 * np.pi / 180
timearray = [0]
solutionvelocity = [v0]
solutionvelocitytotal =[v0]
gravityvelocity = [v0]
x = np.arange(tmin,tmax,h)

#1
# F = ma -> dv/dt = F/m -> dE/dt = mv * dv/dt
# dE/dt = P -> dv/dt = P/mv


#2
# F +c2v^2 = ma  , dv/dt = F/m + c2v^2/m 

# F +c1v +c2v^2 = ma

# F +c1v +c2v^2 +Fg * sin(theta) = ma

# dv/dt = P /mv
def velocity(v):
    function = P/(m*v) + (c2 * v**2) / m  #acceleration
    return function


#v_new = v_old + dv/dt * dt
def eulerV(v,h):
    return v + velocity(v)*h  #velocity

for i in range(1,len(x)):
    solutionvelocity.append(eulerV(solutionvelocity[-1],h))

#total drag

def velocity2(v):
    function = P/(m*v) + (c1 * v) / m + (c2 * v**2) / m  #acceleration
    return function


#v_new = v_old + dv/dt * dt
def eulerV2(v,h):
    return v + velocity2(v)*h  #velocity

for i in range(1,len(x)):
    solutionvelocitytotal.append(eulerV2(solutionvelocitytotal[-1],h))

#total drag with gravity

def velocity3(v):
    function = P/(m*v) + (c1 * v) / m + (c2 * v**2) / m + (Fg * np.sin(theta)) / m  #acceleration
    return function


#v_new = v_old + dv/dt * dt
def eulerV3(v,h):
    return v + velocity3(v)*h  #velocity

for i in range(1,len(x)):
    gravityvelocity.append(eulerV3(gravityvelocity[-1],h))
plt.plot(x,solutionvelocity,color='purple')
plt.title('bicycle velocity with quadratic drag')
plt.xlabel('t (s)')
plt.ylabel('v (m/s)')
plt.show()

plt.plot(x,solutionvelocitytotal,color='pink')
plt.title('bicycle velocity with total drag')
plt.xlabel('t(s)')
plt.ylabel('v (m/s)')
plt.show()

plt.plot(x,gravityvelocity,color='blue')
plt.title('bicycle velocity with total drag and gravity')
plt.xlabel('t(s)')
plt.ylabel('v (m/s)')
plt.show()