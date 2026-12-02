def summarize_scores(student_name, *marks, **meta):
    avg = round(sum(marks) / len(marks), 2) if marks else 0
    return {
        "student": student_name,
        "average": avg,
        "details": meta
    }

report = summarize_scores("Sumanth", 85, 90, 92, batch="Job-Ready-60", city="Bengaluru")
print(report)


with open("d:/python/job-ready-60/day3/notes.txt", "w", encoding="utf-8") as f:
    f.write("Day 3: File handling in python\n")
    f.write("Always use utf-8 enconding while reading/writing files\n")

with open("d:/python/job-ready-60/day3/notes.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)