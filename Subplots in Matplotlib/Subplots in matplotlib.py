import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0,5,11) #0 sy 5 tk 11 values dy ga same difference k sath
print(x)
y = x**2
print(y)

plt.subplot(2,2,1) #2 rows and 2 columns with 1st index photo
plt.subplot(2,2,4)
plt.plot(x,y)
plt.subplot(2,2,2)
plt.subplot(2,2,3)
plt.show()

#Practice 2nd Time
plt.subplot(2,2,2)
plt.title("Subplot-2")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.plot(x,y)

#Practice 3rd Time
plt.subplot(2,2,3)
plt.title("subplot-3")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.plot(x,y)
plt.show()