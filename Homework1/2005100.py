import matplotlib.pyplot as plt
import numpy as np

r=.06
g=9.8

def f(x):
    return r*x*x-x*x*x/3-.55*4*(1/3)*r*r*r;

def fprime(x):
    return 2*x*r-x*x

def bisection(low,high,err,maxit):
    if(f(low)*f(high)>=0):
        return 'Provide better range'
    xprev=(low+high)/2
    if(f(xprev)*f(low)<0):
        high=xprev
    elif f(xprev)*f(low)>0:
        low=xprev
    else:
        return 'Solution is '+xprev
    i=2
    while(i<=maxit):
        xm=(low+high)/2
        if(f(xm)*f(low)<0):
            high=xm
        elif f(xm)*f(low)>0:
            low=xm
        else:
            return 'Solution is '+xm
        try:
            error=abs((xprev-xm)/xm)*100
        except:
            return 'Division by zero occured'
        print("Error after "+str(i)+"th iteration: "+str(error)+"%")
        if(error<err):
            return 'Solution is: '+str(xm)
        i+=1
        xprev=xm
    return 'Maximum iteration limit reached'

def newton_rhapson(val,err,maxit):
    i=1
    oldval=val
    while(i<=maxit):
        try:
            newval=oldval-f(oldval)/fprime(oldval)
            error=abs((newval-oldval)*100/newval)
        except:
            return 'Division by zero occured'
        else:
            print("Error after "+str(i)+"th iteration: "+str(error)+"%")
            if(error<=err):
                return 'Solution is: '+str(newval)
            i+=1
            oldval=newval
            
    return 'Maximum iteration limit reached'

x=np.linspace(-.1,.2,1000)
plt.close('all')
plt.plot(x,f(x),linestyle='-',markerfacecolor='k',label='f(x)')
plt.legend(loc='best')
plt.grid()
plt.show()

print(bisection(.05, .10, .005, 100))
print(newton_rhapson(0.07, .005, 100))