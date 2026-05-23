# -*- coding: utf-8 -*-
"""
Created on Mon Feb 20 11:23:21 2023

@author: swarup
"""

import numpy as np
import matplotlib.pyplot as plt
import math

div_zero="Division By Zero Occured"
e=np.e
def linear_regression(x,y):
    a=0
    b1=0
    b2=0
    sum=0
    sqsum=0
    n=len(x)
    flag=False
    for i in range(n):
        if(x[i]==0 and y[i]==0):
            flag=True
            break
    if flag==True:
        for i in range(len(x)):
            a+=x[i]*y[i]
            sqsum+=x[i]*x[i]
        try:
            ans=a/sqsum
            return [0,ans]
        except:
            return div_zero

    for i in range(len(x)):
        a+=x[i]*y[i]
        b1+=x[i]
        b2+=y[i]
        sqsum+=x[i]*x[i]
        sum+=x[i]
    try:
        a1=(a*n-(b1*b2))/(n*sqsum-sum*sum)
        a0=(sqsum*b2-b1*a)/(sqsum*n-sum*sum)
        return np.array([a0,a1])
    except:
        return div_zero
    
def f(x,a,b):
    return (a*x*x)/(b+x*x)

x=[0.5,.8,1.5,2.5,4.0]
y=[1.1,2.4,5.3,7.6,8.9]
newx=[]
newy=[]
for val in x:
    newx.append(1/(val*val))
for val in y:
    newy.append(1/val)
    
X=np.array(newx)
Y=np.array(newy)
ans=linear_regression(X, Y)
a=1/ans[0]
b=a*ans[1]

plt.scatter(np.array(x), np.array(y))
Xvals=np.linspace(0.1,5,100)
Yvals=f(Xvals,a,b)
plt.plot(Xvals,Yvals)
prediction1=f(2.0,a,b)
prediction2=f(4.5,a,b)
print("Value of (a,b) is ("+str(a)+","+str(b)+")")
print("Value at x=2.0 is "+str(prediction1))
print("Value at x=4.5 is "+str(prediction2))
plt.scatter([2.0,4.5],[prediction1,prediction2])
plt.show()