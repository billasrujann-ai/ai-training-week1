salaries = [30000, 45000, 75000, 68000]
total = 0

for s in salaries:
    total += s
    print(f"Current salary: {s}, Running total: {total}")

print("Final total:", total)