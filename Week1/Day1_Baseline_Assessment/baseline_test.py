questions = [
    ("25 + 35 = ", "60"),
    ("17 % 5 = ", "2"),
    ("Is 24 even or odd? ", "even"),
    ("Largest of 12, 45, 30? ", "45"),
    ("How many iterations in range(5)? ", "5"),
]
score = 0
for i, (q, expected) in enumerate(questions, 1):
    if input(f"{i}. {q}").strip().lower() == expected:
        score += 1
print(f"Baseline score: {score}/{len(questions)}")
print("Record your actual score and notes in assessment_results.md")
