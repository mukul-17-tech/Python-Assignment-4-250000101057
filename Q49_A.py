#User defined module for student marks calculations

def total_marks(marks):
    return sum(marks)

def average_marks(marks):
    return sum(marks) / len(marks)

def percentage(marks, max_per_subject=100):
    return (sum(marks) / (len(marks) * max_per_subject)) * 100