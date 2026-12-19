
marks_list = [78, 35, 92, 40, 61]
marks_tuple = tuple(marks_list)

print("Marks List:", marks_list, "| Data type:", type(marks_list))
print("Marks Tuple:", marks_tuple, "| Data type:", type(marks_tuple))

highest_mark = max(marks_list)
lowest_mark = min(marks_list)
print("Highest mark:", highest_mark)
print("Lowest mark:", lowest_mark)

passed_count = (
    (marks_list[0] >= 40)
    + (marks_list[1] >= 40)
    + (marks_list[2] >= 40)
    + (marks_list[3] >= 40)
    + (marks_list[4] >= 40)
)
print("Number of students who scored at least 40:", passed_count)

all_valid = (
    (0 <= marks_list[0] <= 100)
    and (0 <= marks_list[1] <= 100)
    and (0 <= marks_list[2] <= 100)
    and (0 <= marks_list[3] <= 100)
    and (0 <= marks_list[4] <= 100)
)
print("Are all marks valid (0 to 100)?:", all_valid)

marks_list[1] = 45
print("Updated Marks List:", marks_list)
