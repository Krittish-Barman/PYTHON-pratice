def a(n):
    if(n==0):
        return
    print(n)
    a(n-1)
    
    
a(10)


#factorial in recursion
def fact(v):
    if(v==0 or v==1):
        return 1
    else:
        return v * fact(v-1)
        

print(fact(5))



#n number total sum


def cal_sum(j):
    if(j==0):
        return 0
    print(j)
    return cal_sum(j-1) + j
sum = cal_sum(5)
print(sum)

cal_sum(10)