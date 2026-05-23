# -*- coding: utf-8 -*-
"""
Created on Sun Jan 22 21:38:27 2023

@author: swarup
"""

import numpy as np
import csv


def fd(arr):
    if len(arr)==1:
        return arr[0,1]
    else:
        return (fd(arr[1:])-fd(arr[0:len(arr)-1]))/(arr[len(arr)-1,0]-arr[0,0])

def f(x,arr):
    n=0
    ans=0.0
    while n<len(arr):
        bn=fd(arr[0:n+1])
        k=0
        while k<n:
            bn=bn*(x-arr[k,0])
            k=k+1
        ans+=bn
        n=n+1
    return ans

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
    
    
a=np.array([[10,227.04],[
15,362.78],[20,517.35],[22.5,602.97]])
print(lag_f(16,a))