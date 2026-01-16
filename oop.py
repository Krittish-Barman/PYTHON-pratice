class student:
    #name = "KRITTISH"
    def __init__(self):
        pass    
    college_name = "abc college"
    def __init__(self, fullname, marks):
        self.name = fullname
        self.marks = marks
        print("adding new student in database..")


#object create
    
s1 = student("krittish", 92)
print(s1.name, s1.marks)

s2 = student("manami", 89)
print(s2.name, s2.marks)


print(s1.college_name)




#methods
class student:
    #name = "KRITTISH"
    def __init__(self):
        pass    
    college_name = "abc college"
    def __init__(self, fullname, marks):
        self.name = fullname
        self.marks = marks
        print("adding new student in database..")
    def welcome(self):
        print("welcome student", self.name,)

    def get_marks(self):
        return self.marks

s3 = student("KRITTISH", 97)
s3.welcome()
print(s3.get_marks())