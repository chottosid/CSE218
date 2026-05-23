import math

def nearest(x,n):
    i=math.floor(x)+1
    j=math.floor(x)
    cnt=0
    l=[]
    while cnt<n:
        if i%5==0 and i<=200:
            cnt+=1
            l.append(i//5)
        if j%5==0 and j>=0:
            cnt+=1
            l.append(j//5)
        i=i+1
        j=j-1

    l.sort()
    return l[0]
    
print(nearest(19,5))