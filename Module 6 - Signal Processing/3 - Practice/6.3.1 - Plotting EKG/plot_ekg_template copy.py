
import matplotlib.pyplot as plt
import numpy as np

# import the CSV file using numpy
path = '../../../data/ekg/mitdb_201.csv'

# load data in matrix from CSV file; skip first two rows; set a comma as the delimiter
# YOUR CODE HERE
data = np.loadtxt(path, delimiter=',', skiprows=2)
time = data[0 , :]
MLII = data[: , 1]
V1 = data[: , 2]

plt.title('EKG Data')
plt.xlabel('Time(s)')
plt.ylabel('V1(mV)')
plt.xlim(0 , 1000)
plt.plot(time, V1)
# plt.plot(time, MLII)
plt.show()
# save each vector as own variable

### Your code here ###



# use matplot lib to generate a single

### Your code here ###