class Student:
    # name = "Aniket Gapat"
    # def __int__(self):
    #     print("New Student")
    College_name = "ABC College"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        print("Adding new student in database...")
    
    def welcome(self):
        print("Welcome", self.name)

# s1 = Student()
# print(s1.name)

s2 = Student("Aniket Shrimant Gapat", 85)
print(s2.name , s2.marks, s2.College_name)
print(Student.College_name)
s2.welcome()

del Student.College_name
del s2
# print(s2)
# print(s2.College_name)

print("Create a student class that takes name & marks of 3 subjects as arguments in constructor. Then create a method to print the average.")

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    @staticmethod
    def welcome():
        print("Welcome")

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val  
        print("Hi", self.name, "your avg marks are:", sum/3)

d1 = Student("Ironman", [98, 96, 94])
d1.get_avg()

d1.welcome()

d1.name = "Tony Stark"
d1.get_avg()