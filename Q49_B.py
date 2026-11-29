#Importing user defined module
import Q49_A as marks_module

name = "Mukul"
marks = [80, 75, 90, 85, 70]
print("Student:", name)
print("Total     :", marks_module.total_marks(marks))
print("Average   :", marks_module.average_marks(marks))
print("Percentage:", marks_module.percentage(marks), "%")