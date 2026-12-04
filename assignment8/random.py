import numpy as np
from matplotlib import pyplot as plt
import random


n = 100
num_walkers = 500
all_walks = []
steps = np.arange(n + 1)

for walker in range(num_walkers):
    walk = [0]
    for step in range(n):
        walk.append(walk[-1] + random.randint(-1, 1))
    all_walks.append(walk)

all_walks = np.array(all_walks)  

mean = np.mean(all_walks, axis=0)
mean_squared = np.mean(all_walks**2, axis=0)
RMS = np.sqrt(mean_squared)
#print(steps)

# I also included RMS because I was curious about the result

print(f"Mean displacement at step {n}:",mean[-1])
print(f"Mean squared displacement at step {n}:",mean_squared[-1])
print(f"Root mean squared at step{n}:",RMS[-1])

plt.plot(steps,mean_squared)
plt.title('mean squared distance of walkers')
plt.xlabel('Step number')
plt.ylabel('distance from origin (m)')
plt.show()
