#function defination

def calculate_sum(a, b): # perameters(a and b)
    sum = a + b
    print(sum)
    return sum


calculate_sum(5, 10) # function call

def hel():
    print("hellow")

hel()

# average of 3 no
def avg(g, h, j):
    o = {(g + h + j) / 3}
    print(o)
    
avg(4, 5, 7)

#default perameter
def cal_p(a=1, b=1):
    print(a * b)
    return a * b
    
cal_p()
    
#list lenth

def a(list):
    
    print(len(list))

b = [1, 5, 9, 6]

a(b)


#print element

def a(list):
    
    print(len(list))

b = [1, 5, 9, 6]
c = [4, 5, 6, 8]

a(b)
a(c)

def d(list):
    print(list)
    
d(b)


#factorial
def h(n):
    fact = 1
    for i in range(1, n+1):
         
     
        fact *= i
    print(fact)
    
h(6)


#ind to doler convert
def p(a, b = 83):
    print(a*b)
    
p(5)

#odd even check by python
def k():
    l = int(input("enter a no:"))
    if(l % 2 == 0):
        print("even")
    else:
        print("odd")
        
k()