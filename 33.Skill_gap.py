required_skills = set(input("Enter required skills separated by space: ").split())
student_skills = set(input("Enter student skills separated by space: ").split())

missing_skills = required_skills - student_skills
extra_skills = student_skills - required_skills

print("Missing skills:", missing_skills)
print("Extra skills:", extra_skills)
