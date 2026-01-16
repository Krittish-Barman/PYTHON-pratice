a = ["KRITTISH", "MANAMI", "RIKI", "GURIA"]

for val in a:
    print(val)

#optional / if you want then do
else:
    print("end")
    
    
b = "krittish barman"
for char in b:
    if(char == "t"):
      print("t found")
      break
    print(char)
#we use else where we want if not work then else ....if we need to print sure then don't use else
print("end")

d = [1, 4, 9, 25, 36, 49, 64, 81, 100]
for c in d:
    print(c)
    

x = int(input("give a no"))  
idx = 0
e = [1, 2, 16, 25, 36, 49, 64, 81, 100]

for f in e:
    if(f == x):
        print("x found here", idx )
        break
    idx += 1
else:
        print("not found")
print("end")