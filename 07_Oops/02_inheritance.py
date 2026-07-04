class Person:
    def greeting(self):
        print("Hello")

class Student(Person):
    def study(self):
        print("Studying Python")


s = Student()
s.greeting()
s.study()