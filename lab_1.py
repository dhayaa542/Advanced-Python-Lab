class Student:                                   # base class
    def __init__(self, name, reg_no, marks):
        self.__name = name                       # private variable
        self.__reg_no = reg_no                   # private variable
        self.__marks = marks                     # private variable

    def get_name(self):                          # getter
        return self.__name

    def get_marks(self):                         # getter
        return self.__marks

    def set_marks(self, marks):                  # setter
        self.__marks = marks

    def display(self):                           # common display method
        print("Name   :", self.__name)
        print("Reg No :", self.__reg_no)
        print("Marks  :", self.__marks)


class UGStudent(Student):                        # derived class
    def __init__(self, name, reg_no, marks, year):
        super().__init__(name, reg_no, marks)    # call base constructor
        self.__year = year

    def display(self):                           # method overriding
        print("--- UG Student ---")
        super().display()
        print("Year   :", self.__year)


class PGStudent(Student):                        # derived class
    def __init__(self, name, reg_no, marks, project):
        super().__init__(name, reg_no, marks)
        self.__project = project

    def display(self):                           # method overriding
        print("--- PG Student ---")
        super().display()
        print("Project:", self.__project)


s1 = UGStudent("Arun", 101, 85, 2)               # object
s2 = PGStudent("Meera", 201, 90, "Library App")  # object

s1.display()
s2.display()

s1.set_marks(95)                                 # update private data
print("Updated marks of", s1.get_name(), ":", s1.get_marks())