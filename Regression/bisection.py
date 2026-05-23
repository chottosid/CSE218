error=1e-6
def bisection(low,high,err,maxit,f,x,y):
    if(f(low,x,y)*f(high,x,y)>=0):
        return 'Provide better range'
    xprev=(low+high)/2
    if(f(xprev,x,y)*f(low,x,y)<0):
        high=xprev
    elif f(xprev,x,y)*f(low,x,y)>0:
        low=xprev
    else:
        return xprev
    i=2
    while(i<=maxit):
        xm=(low+high)/2
        if(f(xm,x,y)*f(low,x,y)<0):
            high=xm
        elif f(xm,x,y)*f(low,x,y)>0:
            low=xm
        else:
            return xm
        if(error<err):
            return xm
        i+=1
        xprev=xm
    return 'Maximum iteration limit reached'