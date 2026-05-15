import csv

def read_student_data(file_name):
    students = []
    try:
        with open(file_name, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                row['Score'] = float(row['Score'])
                students.append(row)
    except FileNotFoundError:
        print("Error: students.csv file not found!")
    return students

def classify_grade(score):
    if score >= 90: return 'A'
    elif score >= 80: return 'B'
    elif score >= 70: return 'C'
    elif score >= 60: return 'D'
    else: return 'F'

def calculate_stats(students):
    if not students: return 0, 0, 0
    scores = [s['Score'] for s in students]
    avg = sum(scores) / len(scores)
    return avg, max(scores), min(scores)

def generate_report(students, avg, high, low):
    with open('grade_report.txt', mode='w') as f:
        f.write("--- Student Grade Report ---\n")
        f.write(f"{'Name':<10} {'Score':<10} {'Grade':<5}\n")
        f.write("-" * 30 + "\n")
        for s in students:
            grade = classify_grade(s['Score'])
            f.write(f"{s['Name']:<10} {s['Score']:<10} {grade:<5}\n")
        f.write("-" * 30 + "\n")
        f.write(f"Average: {avg:.2f}\n")
        f.write(f"Highest: {high}\n")
        f.write(f"Lowest: {low}\n")

def main():
    data = read_student_data('students.csv')
    if data:
        avg, high, low = calculate_stats(data)
        generate_report(data, avg, high, low)
        print("Success! grade_report.txt has been generated.")

if __name__ == "__main__":
    main()