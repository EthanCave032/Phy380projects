import numpy as np
from matplotlib import pyplot as plt

#Code for solving ODEs
tmin = 0
tmax = 200

h = 0.1 #dt = 0.1s
m = 70 #kilograms
P = 400 #Watts
v0 = 4 #m/s

timearray = [0]
solutionvelocity = [v0]
x = np.arange(tmin,tmax,h)


# F = ma -> dv/dt = F/m -> dE/dt -> mv * dv/dt
# dE/dt = P -> dv/dt = P/mv


def velocity(v):
    function = P / (m*v)  #acceleration
    return function


def eulerV(v,h):
    return v + velocity(v)*h #velocity

for i in range(1,len(x)):
    solutionvelocity.append(eulerV(solutionvelocity[-1],h))

    
plt.plot(x,solutionvelocity,color='purple')
plt.title('Velocity of the bicycle over time')
plt.xlabel('time (s)')
plt.ylabel('velocity (m/s)')
plt.show()

