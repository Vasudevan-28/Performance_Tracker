from datetime import datetime

def performance_track(comp, pend, bugs):
    return (comp * 10) - (pend *3) - (bugs * 5)

n = int(input("Enter number of team members: "))

members  = []

for i in range(n):
    print(f"\nEnter details for member {i+1}:")
    name = input("Name : ")
    comp = int(input("Completed tasks : "))
    pend = int(input("Pending tasks: "))
    bugs = int(input("Bugs : "))

    analysis = performance_track(comp, pend, bugs)

    members.append({"name" : name, "completed" : comp, "pending": pend, "bugs": bugs, "score" : analysis})

members.sort(key=lambda x: x["score"], reverse=True)
print(members)

now = datetime.now()
current = now.strftime("%Y-%m-%d %H:%M:%S")

lines =[]
lines.append(f"\nTask Performance Report - {current} ")
lines.append("-" * 60)
lines.append(f"{'Rank':<5}{'Name':<12}{'Completed':<12}{'Pending':<12}{'Bugs':<8}{'Analysis':<6}")

lines.append("-"*60)

for i, m in enumerate(members, start=1):
    lines.append(f"{i:<5}{m['name']:<12}{m['completed']:<12}{m['pending']:<12}{m['bugs']:<8}{m['score']}")

lines.append("\n")

for line in lines:
    print(line)

with open('task_performance_report.txt', '+a') as f:
    for line in lines:
        f.write(line + "\n")

print("\n Report has been generated...")