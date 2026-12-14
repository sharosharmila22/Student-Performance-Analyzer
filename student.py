
# Function 1: Calculate Grade
def calculate_grade(marks, pass_mark=40):

    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    elif marks >= pass_mark:
        return "E"
    else:
        return "F"


# Function 2: Calculate Average using *args
def average(*marks):

    if len(marks) == 0:
        return 0

    return sum(marks) / len(marks)


# Lambda, map and filter examples
def functional_examples():

    numbers = [45, 60, 75, 90, 35]

    # Map: Add 5 grace marks
    updated_marks = list(map(lambda x: min(x + 5, 100), numbers))

    # Filter: Select marks above 50
    passed_marks = list(filter(lambda x: x >= 50, numbers))

    print("\nOriginal Marks:", numbers)
    print("Marks after Grace:", updated_marks)
    print("Marks above 50:", passed_marks)


# Parent Class
class Student:

    def __init__(self, name, marks):

        self.name = name

        # Private marks attribute
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def get_average(self):
        return average(*self.__marks)

    def get_remark(self):
        return "Regular Student"


# Child Class
class TopperStudent(Student):

    def get_remark(self):
        return "Excellent Performance! Keep it up."


# Main program
if __name__ == "__main__":

    print("GRADE:", calculate_grade(85))
    print("AVERAGE:", average(80, 75, 90, 85, 70))

    functional_examples()

    # Create Student object
    student1 = Student("Divya", [70, 63, 75, 75, 79])

    print("\nSTUDENT DETAILS")
    print("Name:", student1.name)
    print("Marks:", student1.get_marks())
    print("Average:", round(student1.get_average(), 2))
    print("Remark:", student1.get_remark())

    # Create TopperStudent object
    topper1 = TopperStudent("Praveen", [90, 85, 88, 92, 95])

    print("\nTOPPER DETAILS")
    print("Name:", topper1.name)
    print("Average:", round(topper1.get_average(), 2))
    print("Remark:", topper1.get_remark())
