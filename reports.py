import csv
from statistics import median
from collections import defaultdict
from tabulate import tabulate

def calculate_median_coffee(data):
    """Считает медиану трат на кофе по каждому студенту."""
    student_expenses = defaultdict(list)
    
    for row in data:
        try:
            name = row['student']
            spent = float(row['coffee_spent'])
            student_expenses[name].append(spent)
        except (KeyError, ValueError):
            continue

    report_data = []
    for student, expenses in student_expenses.items():
        report_data.append([student, median(expenses)])

    
    report_data.sort(key=lambda x: x[1], reverse=True)
    return report_data, ["Студент", "Медиана трат на кофе"]


REPORT_TYPES = {
    "median-coffee": calculate_median_coffee,
}