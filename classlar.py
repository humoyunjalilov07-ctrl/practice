"""CLASS
(1) What is class
(2) Ordinary and Static properties
(3) Special methods
"""

print("===== What is class ======")
# class - blueprint for object creation!
# structure > state, constructor, method,


class Person:
    # state
    message = "class state property"

    # constructor
    def __init__(
        self,
        name,
        age,
    ):
        self.name = name
        self.age = age

    # method

    def introduce(self):
        print(f"{self.name} says: how do you do!")

    def say_age(self):
        print(f"{self.name} says i am {self.age}!")

    @classmethod
    def explain(cls):
        print(f"stetic method property executed")


person1 = Person("justin", 25)
person2 = Person("BEK", 20)
person3 = Person("Adam", 22)
person4 = Person("sevgidan kuygan bori", 35)


print("===== Ordinary properties ======")
#  ordinary state call
print(f"person1.name:", person1.name)


# ordinary method call
person1.introduce()
person2.say_age()


print("===== Static properties ======")
#  static state call
new_message = Person.message
print(f"new_message:", new_message)

# static method
Person.explain()


print("===== Special/magic methods  ======")
# Python'smost common special methods are below:
# init new str call getitem eq len ...


class Car:
    # state
    desciption = "this class maker cars"

    # constructor
    def __new__(cls, *args):
        print(f"*__new__*")
        return super().__new__(cls)

    def init__(self, name, year):  # __init => initialize special method
        self.name = name
        self.year = year

    # methods
    def start_engine(self):
        print(f"the {self.name} started engine!")

    def stop_engine(self):
        print(f"the {self.name} stopped engine!")

    def __str__(self):
        return f"{self.name} was produced in {self.year} year!"

    def __call__(self):
        print(f"Object called as function")
        return True


my_car = Car("Ferrai", 2025)
my_car.start_engine()
my_car.stop_engine()

print("-----")
your_car = Car("tayyota", 2026)
print(your_car)
responce = your_car()  # call
print("responce:", responce)
