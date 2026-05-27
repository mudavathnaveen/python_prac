# complete numpy code (All quations)
import numpy as np 

#corrected data 
names = ["sima", "rohan", "raj","abhay", "john", "amit"]
grades = [45, 65, 75, 35, 85, 40]
classes = ["A", "B", "C", "D", "E", "F"]

#CREATE ARRAY 
data = np.array(list(zip(names, grades, classes)))

print("Full data:\n", data)
#q1: names & count from class E with > 50 marks 
q1= data[(data[:, 2] == "E") & (data[:, 1].astype(int)>50)]
print("Names:", q1[:, 0])
print("count:",len(q1))