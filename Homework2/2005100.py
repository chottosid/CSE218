# -*- coding: utf-8 -*-
"""
Created on Wed Jan  4 15:30:07 2023

@author: swarup
"""

import numpy as np


def GaussianElimination(A,B,pivot,showall):
    
    #forward elimination
    rows=cols=len(A)
    if(not pivot):
        for i in range(rows):
            for j in range(i+1,rows):
                if A[i,i]==0:
                    return np.array([])
                mult=A[j,i]/A[i,i]
                A[j]-=mult*A[i]
                B[j]-=mult*B[i]
                if(showall):
                    print("A is :", A)
                    print("B is:", B)
    else:
        for i in range(rows):
            pivot_index=i
            for j in range(i+1,rows):
                if abs(A[j,i])>abs(A[pivot_index,i]):
                    pivot_index=j
            A[[i,pivot_index],:]=A[[pivot_index,i],:]
            B[[i,pivot_index]]=B[[pivot_index,i]]
            for j in range(i + 1,rows):
                if A[i,i]==0:
                    return np.array([])
                mult=A[j,i]/A[i,i]
                A[j,:]-=mult*A[i,:]
                B[j]-=mult*B[i]
                if showall:
                    print("A is :",A)
                    print("B is:",B)
    
    if(showall):
        print("The determinant of Coefficient Matrix is: ",np.linalg.det(A))
    
    #backwarf substitution
    x=np.zeros(rows)
    for i in range(rows-1,-1,-1):
        if A[i,i]==0:
            return np.array([])
        x[i]=(B[i]-np.dot(A[i,i+1:],x[i+1:]))/A[i,i]
    
    return x

#driver program
#taking user input
n=int(input("Enter number of rows: "))
a=[]
b=[]
print("Enter A: ")
for i in range(n):
    x=input()
    x=x.split(" ")
    for elem in x:
        a.append(elem)  
print("Enter B: ")
for i in range(n):
    x=float(input())
    b.append(x)
    
#calculating and printing solutions
x=GaussianElimination(np.array(a,dtype='float').reshape(n,n),np.array(b,dtype='float').reshape(-1,1), True,True)
if len(x)==0:
    print("Error Occured")
else:
    print("The solution is: ")
    for elem in x:
        print('%.4f'%elem)