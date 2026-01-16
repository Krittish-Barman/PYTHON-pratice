f = open("D:/python/krittishb.txt", "r")  # forward slash দিয়ে path ঠিক করা
data = f.read()
print(type(data))   # type check
print(data)         # file content print

f = open("D:/python/krittishb.txt", "a")
f.write("I am the bes")
f.close()
