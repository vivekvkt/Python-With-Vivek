"""Additional practice solutions."""

# Convert minutes into hours and remaining minutes
minutes = 135
hours, remaining_minutes = divmod(minutes, 60)
print(f"{hours} hour(s), {remaining_minutes} minute(s)")

# Calculate rectangle area
length = 12.5
width = 4
area = length * width
print("Area:", area)

# Calculate average of five subject marks
marks = [80, 75, 92, 88, 85]
total = sum(marks)
average = total / len(marks)
percentage = total / (len(marks) * 100) * 100
print("Total:", total, "Average:", average, "Percentage:", percentage)
