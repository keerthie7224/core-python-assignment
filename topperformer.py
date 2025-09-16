def calculate_average(marks):
    return round(sum(marks) / len(marks), 2)

def track_performance(students):
    averages = {}
    for student, marks in students.items():
        averages[student] = calculate_average(marks)

    top_student = max(averages, key=averages.get)
    return averages, top_student

students = {"John": [85, 78, 92], "Alice": [88, 79, 95], "Bob": [70, 75, 80]}

averages, top_performer = track_performance(students)

print("Average Marks:", averages)
print("Top Performer:", top_performer)
