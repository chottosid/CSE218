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
    
def f(x,l):
    temp=1
    ans=0
    for coeff in l:
        ans+=temp*coeff
        temp*=x
    return ans

x=[0.01,.03,.05,.07,.09,.11,.13,.15,.17,.19,.21]
y=[1.03,1.06,1.38,2.09,3.54,6.41,12.6,22.1,39.05,65.32,99.78]
X=np.array(x)
Y=np.array(y)
ans=linear_regression(X, Y)

plt.scatter(X, Y)
Xvals=np.linspace(0,.25,100)
Yvals=f(Xvals,ans)
plt.plot(Xvals,Yvals)
plt.show()
