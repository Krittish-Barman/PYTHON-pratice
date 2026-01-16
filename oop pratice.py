class student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    @staticmethod
    def hellow():
        print("hello")

    def get_avg(self):
        sum = 0 
        for val in self.marks:
            sum += val
            print("hi", self.name, "your avg scor is:", sum/3)
s1 = student("tony", [99, 85, 92])
s1.get_avg()


s1.name = "ironman"
s1.get_avg()
s1.hellow()