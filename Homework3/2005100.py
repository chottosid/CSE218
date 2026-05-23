# -*- coding: utf-8 -*-
"""
Created on Thu Feb  2 02:51:16 2023

@author: swarup
"""
import matplotlib.pyplot as plt
c=5*1e-4
def fnc(x):
    return -(6.73*x+6.725*1e-8+7.26*(1e-4)*c)/(3.62*x*(1e-12)+3.908*x*c*(1e-8))

def trapezoid(fnc,a,b,n):
    ans=0
    h=(b-a)/n
    for i in range(1,n):
        ans+=fnc(a+i*h)
    sol=((b-a)/(2*n))*(fnc(a)+fnc(b)+2*ans)
    return sol

def simpson(fnc,a,b,n):
    ans=0
    h=(b-a)/n
    for i in range(0,n):
        ans+=(h/6)*(fnc(a+i*h)+fnc(a+(i+1)*h)+4*fnc((a+i*h+a+(i+1)*h)/2))
    return ans

co=1.22*1e-4
# print(trapezoid(fnc,.75*co,.25*co,100))
# for i in range(2,100+1):
#     a=trapezoid(fnc,.75*co,.25*co,i-1)
#     b=trapezoid(fnc,.75*co,.25*co,i)
#     print("Error ",abs((b-a)*100/b))
    
# print(simpson(fnc,.75*co,.25*co,100))
# for i in range(2,100+1):
#     a=trapezoid(fnc,.75*co,.25*co,i-1)
#     b=trapezoid(fnc,.75*co,.25*co,i)
#     print("Error ",abs((b-a)*100/b))
xvalues=[1.22, 1.20, 1.0, 0.8, 0.6,0.4, 0.2]
yvalues=[]
for value in xvalues:
    yvalues.append(simpson(fnc,1.22*1e-4,value*1e-4,5))

plt.title("Time vs Concentration")
plt.xlabel("Oxygen concentration $\mathregular{(10^{-4} mol/cm^{3})}$")
plt.ylabel("Time(s)")
plt.plot(xvalues,yvalues,marker="o")
plt.show()