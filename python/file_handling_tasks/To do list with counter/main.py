filename = "tasks.txt"

completed = 0
incomplete = 0

with open(filename, "r") as f:
    for line in f:
        status = line.strip().split(",")[1].strip().lower()
        if status == "done":
            completed += 1
        elif status == "not done":
            incomplete += 1

print(f"Completed: {completed}")
print(f"Incomplete: {incomplete}")
