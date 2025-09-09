import numpy as np
import pandas as pd 

data = np.array([1,2,3,4,5])
#print(data)
#print(type(data))

matrix = np.array([[1,2,3],[4,5,6]])
#print(matrix)
#print(matrix.shape)

zeros = np.zeros((2, 3))
ones = np.ones((2, 3))
sequence = np.arange(0,10,2)
linspace = np.linspace(0,1,5)
#print(zeros.dtype)
#print(ones.size)
#print(sequence.ndim) 
#print(linspace)


arr = np.array([[10,20,30],
                [40,50,60],
                [70,80,90]])
element = arr[1, 1]
#print(element)  

subarray = arr[0:2, 1:3]
#print(subarray)

mask = arr >= 50
#print(mask)

reshaped = arr.reshape(1, 9)
#print(reshaped)

reshaped_auto = arr.reshape(-1, 3)
#print(reshaped_auto)

data = np.array([12,15,20,22,23,25,30])
mean_val = np.mean(data)
median_val = np.median(data)
std_val = np.std(data)

print("Mean:", mean_val)
print("Median:", median_val)
print("Standard Deviation:", std_val)

matrix = arr.copy()
col_means = np.mean(matrix, axis=0)
row_stds = np.std(matrix, axis=1)
print("Column Means:", col_means)
print("Row Standard Deviations:", row_stds)

q1 = np.percentile(data, 25)
q3 = np.percentile(data, 10)
print("25th Percentile (Q1):", q1)
print("100th Percentile (Q3):", q3)

data = {"Name": ["Alice", "Bob", "Charlie"],
        "Age": [25, 30, 35],
        "City": ["New York", "Los Angeles", "Chicago"]}

df = pd.DataFrame(data, index=["a", "b", "c"])
print(df)

#this is a branch
