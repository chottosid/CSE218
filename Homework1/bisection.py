def bisection(low,high,err,maxit,f):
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