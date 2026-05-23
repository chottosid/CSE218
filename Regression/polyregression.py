# -*- coding: utf-8 -*-
"""
Created on Thu Feb 16 02:03:19 2023

@author: swarup
"""

import numpy as np
import matplotlib.pyplot as plt

def sum(x,n):
    ans=0
    for val in x:
        ans+=val**n
    return ans
def mulsum(x,y,i):
    ans=0
    for ind in range(len(x)):
        ans+=y[ind]*(x[ind]**i)
    return ans

def polynomial_regression(x,y,deg):
    mat=np.zeros((deg+1)*(deg+1),dtype=np.longdouble).reshape(deg+1,deg+1)
    n=len(x)
    for i in range(deg+1):
        for j in range(deg+1):
            mat[i,j]=sum(x,i+j)
    
    mat[0,0]=n
    res=np.zeros(deg+1,dtype=np.longdouble).reshape(deg+1,1)
    for i in range(deg+1):
        res[i,0]=mulsum(x,y,i)
    
    ans=GaussianElimination(mat, res, True, False)
    return ans
    

def GaussianElimination(A,B,pivot,showall):
    
    #forward elimination
    rows=len(A)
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

def f(x,l):
    ans=0
    for i in range(len(l)):
        ans+=l[i]*(x**i)
    return ans
#driver program
#taking user input
x=[0.01,.03,.05,.07,.09,.11,.13,.15,.17,.19,.21]
y=[1.03,1.06,1.38,2.09,3.54,6.41,12.6,22.1,39.05,65.32,99.78]
X=np.array(x,dtype=np.longdouble)
Y=np.array(y,dtype=np.longdouble)
ans=polynomial_regression(X, Y,3)

error =0
for val in y:
    error+=(f(val,ans)-val)**2
print("Error is ",error)

plt.scatter(X, Y)
Xvals=np.linspace(0,.25,100)
Yvals=f(Xvals,ans)
plt.plot(Xvals,Yvals)
plt.show()
