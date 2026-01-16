seq = range(5)
print(seq[0])
for i in seq:
    print(i)

for i in range(10): #stop 
    print(i)

for v in range(2, 10): #(start, stop)
    print(v)

for k in range(2, 10, 2): #(start, stop, step)
    print(k)


#odd no
for h in range(1, 100, 2):
    print(h) 

#print 100 to 1
for r in range(100, 0, -1):
    print(r)

#multipication of n number
n = int(input("give a no"))
for y in range(1, 11):
    print(n * y)

#pass statement
for k in range(5):
    pass
print("pass")

n = 5
sum = 0
for o in range(1, n+1):
    sum += o
    print(sum)
    


#while
t = 1
while t <= n:
    sum += t
    t += 1
    print(sum)
    
    
    
#factorial
g = 5
fact = 1
p = 1
while p <= g:
    fact *= p
    p += 1
    print(fact)


#by for loop
w = 6
fact = 1
for i in range(1, w+1):
    fact *= i
print(fact)
    