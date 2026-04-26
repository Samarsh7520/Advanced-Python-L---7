def fun3(n):
    sum=0
    for i in range(1,n+1):
        for j in range(1,i+1):
            sum+=1
    return sum

print(fun3(4))

# number of iteration will be 10(1+2+3+4)