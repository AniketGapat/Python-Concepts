class Person:
    __name = "Aniket"

    def __hello(self, name):
        print("Hello,", self.__name, "Welcome to the team")

    def welcome(self):
        self.__hello(self.__name)

p1 = Person()

# print(p1.__name)
# p1.__hello()
p1.welcome()