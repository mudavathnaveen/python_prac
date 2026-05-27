'''class A:
    def showA(self):
        print("A")

class B(A):
    def showB(self):
        print("B")

obj = B()
obj.showA()
obj.showB()
import numpy as np

# Corrected Data
names = ["Sima", "Rohan", "Raj", "Abhay", "John", "Amit"]
grades = [45, 65, 75, 35, 85, 40]
classes = ["A", "B", "C", "D", "E", "F"]

# Create array
data = np.array(list(zip(names, grades, classes)))

print("Full Data:\n", data)


# 🔹 Q1: Names & count from class E with >50 marks
q1 = data[(data[:,2] == "E") & (data[:,1].astype(int) > 50)]
print("\nQ1 Names:", q1[:,0])
print("Count:", len(q1))
'''
import numpy as np
names = ["Sima", "Rohan", "Raj","Abhay", "John", "Amit"]
grades = [45, 65,75, 35, 85,40]
classes = ["A", "B", "C", "D", "E", "F"]
# CREATE ARRAY 
data = np.array(list(zip(names,grades,classes)))

print("Full data:\n", data)

#Q1: NAMES & COUNT FROM CLASS E WITH >50 MARKS
q1 = data[(data[:,2] == "E") & (data[:,1].astype(int) > 50)]
print("\n Names:",q1[:,0])
print("count:", len(q1))