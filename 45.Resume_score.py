required_skills = {}
candidate_skills = {}
n = int(input("Enter number of required skills: "))
for _ in range(n):
    skill = input("Enter skill name: ")
    weight = float(input(f"Enter weight for {skill}: "))
    required_skills[skill] = weight
m = int(input("Enter number of candidate skills: "))
for _ in range(m):
    skill = input("Enter candidate skill name: ")
    proficiency = float(input(f"Enter proficiency for {skill} (0-1): "))
    candidate_skills[skill] = proficiency
score = 0
for skill, weight in required_skills.items():
    if skill in candidate_skills:
        score += weight * candidate_skills[skill]

print(f"\nResume Skill Match Score: {score:.2f}")
