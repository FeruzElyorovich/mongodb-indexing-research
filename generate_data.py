
import random

def generate_students(number_of_students=100000):
    departments = [
        "Computer Science",
        "Information Technology",
        "Cyber Security",
        "Software Engineering",
        "Data Science"
    ]

    students = []

    for student_id in range(1, number_of_students + 1):
        student = {
            "student_id": student_id,
            "name": f"Student {student_id}",
            "email": f"student{student_id}@example.com",
            "department": random.choice(departments),
            "year": random.randint(1, 4),
            "gpa": round(random.uniform(2.0, 4.0), 2),
            "enrollment_status": random.choice(
                ["Active", "Inactive"]
            )
        }

        students.append(student)

    return students


if __name__ == "__main__":
    data = generate_students()

    print("Dataset generated successfully!")
    print("Total students:", len(data))
    print("First student:", data[0])
