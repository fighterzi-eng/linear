import numpy as np
import matplotlib.pyplot as plt

origin = np.array([[6, 17],
                   [20, 17],
                   [16, 9],
                   [10, 9],[6,17]])
t1=np.array([[1,0],[0,1]])
x=[]
y=[]
t1=np.array([[-1,0],[0,1]])
for point in origin:
    point=t1@point
    x.append(point[0])
    y.append(point[1])

plt.plot(x,y)

plt.axhline(0)
plt.axvline(0)

plt.xlim(-20, 20)
plt.ylim(-20, 20)

plt.grid(True)   

plt.show()
