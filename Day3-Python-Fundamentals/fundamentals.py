name = "DEVANISANTH A"
count = int("5")
values = [10, 20, 30, 40, 50]

average = sum(values) / len(values)
maximum = max(values)
count_matches = count > 0 and len(values) == count

print(f"{name}: {count} values")
print("Mean:", average, "Maximum:", maximum)
print("Comparison:", count_matches)
