import numpy as np
from matplotlib import pyplot as plt

#Code for solving ODEs
tmin = 0
tmax = 20
h = 0.01
m = 2
k = 3
C = np.sqrt(4*k / m) + 2
y0 = 2
V0 = 0

timearray = [0]

solutionposition = [y0]
solutionvelocity = [V0]
#solution_runge_kutta_velo = [y0]
x = np.arange(tmin,tmax,h)

#real equation for comparision for different values of h



def position(V):
    function = V
    return function

def velocity(V,y):
    return -1*C*V+(-1)*(k/m)*y
    

def eulerX(V,y,h):
    return y + position(V)*h


def eulerV(V,y,h):
    return V + velocity(V, y) * h

#def runge_kutta_2(V,h):
#    k1 = velocity(V)*h
#    k2 = velocity(V+k1/2)*h
#    return V + k2

for i in range(1,len(x)):
    solutionposition.append(eulerX(solutionvelocity[-1],solutionposition[-1],h))
    solutionvelocity.append(eulerV(solutionvelocity[-1],solutionposition[-1],h))
   # solution_runge_kutta_2.append(runge_kutta_2(solution_runge_kutta_2[-1],h))

    
plt.plot(x,solutionposition,color='purple')
plt.title('Overdamped oscillator')
plt.xlabel('time (s)')
plt.ylabel('velocity (m/s)')
plt.show()

plt.plot(x,solutionvelocity,color='pink')
plt.xlabel( 't (s)')
plt.ylabel('a(m/s^2)')
plt.show()

