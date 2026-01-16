i = 1
while i <= 100:
 print(i)
 i+=1
print("loop ended")

i = 100
while i >= 1: #stoping condition
 print(i)
 i-=1
print("loop ended")

#table of a
a = int(input("enter a number :"))
i = 1
while i <= 10:
 print(i * a)
 i += 1
print("table") 

#q4( this question also have travel or traverse )
nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
print(len(nums))
idx = 0
while idx <= len(nums)-1:
#while idx < len(nums)
 
 print(nums[idx])
 idx += 1


#(nums[len(nums)-1])

#search for number x in this tuple using loop
num1 = (1, 5, 6, 9)

x = int(input("enter no"))

i = 0 #initialization 
while i < len(num1):

    if (num1[i] == x):
        print("found at idx", i)
        break
    else:
        print("finding")
    i += 1
print("end of loop")


#comtinue

i = 0 
while i <= 5:
    if(i % 2 == 0):
        i += 1
        continue
    print(i)
    i += 1




