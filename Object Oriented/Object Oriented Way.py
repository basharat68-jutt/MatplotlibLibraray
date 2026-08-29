import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0,5,11) #0 sy 5 tk 11 values dy ga same difference k sath
print(x)
y = x**2
print(y)

fig = plt.figure()
axis1 = fig.add_axes([0.1,0.1,0.8,0.8])
axis1.plot(x,y)

axis2 = fig.add_axes([0.2,0.3,0.6,0.6])
axis2.plot(x,y)
plt.show()

#Practice
fig = plt.figure(dpi=200)
axis1 = fig.add_axes([0.1,0.1,0.8,0.6])
axis1.plot(x,y)

axis2 = fig.add_axes([0.2,0.3,0.2,0.2])
axis2.plot(x,y)
plt.show()