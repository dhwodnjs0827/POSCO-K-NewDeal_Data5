import numpy as np

data=np.array([1,2,3])
print(type(data), data)

a=np.array(['aaaa','bbbb','cdddd',1000,10.2])
print(a, type(a))

b=np.array([10,20,30,'eee'])
print(b, type(b))

c=np.array([10,10.2, 20,20.4])
print(c, type(c))

data=np.array([1,2,3])

result=data+10
print(result)

temp = np.array([30, 30, 30, 30, 29, 30])   *1.8+32
print(temp*1.8+32)

d1 = np.arange(0, 10, 2)
print(d1)

d2 = np.arange(1, 10, 3)
print(d2)

d3 = np.arange(10, 1, -2)
print(d3)

data1 = np.linspace(0, 10, 2)
print(data1)

data2 = np.linspace(0, 10, 4)
print(data2)

data3 = np.linspace(0, 10, 5)
print(data3)

print(type(data3), data3.ndim, data3.shape)