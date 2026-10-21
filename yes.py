class Student:

    def __init__(self, name, section, score):
        self.name = name 
        self.section = section
        self.score = score

    def check_status(self):
        if self.score >= 50:
            print("Passed")
        else:
            print("Failed")

    def display_info(self):
        print("Student Name: ", self.name) 
        print("Section: ", self.section)
        print("Score: ", self.score)   
        print("Pass/Fail", self.check_status())

student1 = Student("Angelica Moralidad", "Ne", 50)
student2 = Student("Iyanna Nedula", "Ne", 50)

student1.display_info()
student2.display_info()