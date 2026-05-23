# -*- coding: utf-8 -*-
"""
Created on Mon Jan 23 11:13:44 2023

@author: swarup
"""
import numpy as np
import math

def lag_f(x,arr):
    ans=0.0
    for i in range(0,len(arr)):
        ans+=L(x,i,arr)*arr[i,1]
    return ans

def L(x,k,arr):
    ans=1.0
    for i in range(0,len(arr)):
        if i==k:
            continue
        else:
            ans*=(x-arr[i,0])/(arr[k,0]-arr[i,0])
    return ans

def get4indices(x):
    i=math.floor(x/5)
    if(i-1<0):
        return 0
    elif i+2>200:
        return 37
    else:
        return i-1

def get5indices(x):
    i=math.floor(x/5)
    if(i-2<0):
        return 0
    elif i+3>200:
        return 36
    else:
        return i-1
    

f=open("stock.txt","r")
lines=f.readlines()
l=[]

for row in lines:
    a=row.split("\t")
    try:
        l.append([float(a[0]),float(a[1])])
    except:
        pass

data=np.array(l)

x=int(input("Enter the day: "))

newdata=data[get5indices(x):get5indices(x)+5]
newdata2=data[get4indices(x):get4indices(x)+4]
print(lag_f(x,newdata))
a2=lag_f(x,newdata2)
print((lag_f(x,newdata)-a2)*100/lag_f(x,newdata))

  


