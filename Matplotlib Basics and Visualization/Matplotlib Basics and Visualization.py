import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0,5,11) #0 sy 5 tk 11 values dy ga same difference k sath
print(x)
y = x**2
print(y)

# plt.plot(x,y)
# plt.title("Hello")
# plt.xlabel("x-axis")
# plt.ylabel("y-axis")
# plt.show()

#subplots
# plt.subplot(2,2,1)
# plt.subplot(2,2,4)
# plt.plot(x,y)
# plt.subplot(2,2,2)
# plt.subplot(2,2,3)
# plt.show()

#Object Oriented Way


#Pactice
x = np.linspace(1,5,11)
y = x**2

plt.plot(x,y)
plt.show()