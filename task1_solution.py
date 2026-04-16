class Student:
    def __init__(self, name, id, degree):
        self.name = name
        self.id = id
        self.degree = degree

    def average(self):
        return sum(self.degree) / len(self.degree)

    def grade(self):
        avg = self.average()
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        else:
            return "D"

    def report(self):
        avg = self.average()
        g = self.grade()
        print("Name:", self.name)
        print("ID:", self.id)
        print("Average:", avg)
        print("Grade:", g)

    def __str__(self):
        self.report()
        return ""


name = input("Enter student name: ")
id = int(input("Enter student id: "))

d1 = float(input("Enter degree 1: "))
d2 = float(input("Enter degree 2: "))
d3 = float(input("Enter degree 3: "))

degrees = [d1, d2, d3]


s1 = Student(name, id, degrees)

print(s1)
