import numpy as np

# problem 1
attendancee_log = [101,102,101,103,104,102,105,101]
unique_count = len(set(attendancee_log))
print("Total unique students: ", unique_count)

# problem 2
def calculate_bonus(profit, employees):
    if employees == 0: return 0
    return profit/employees

# problem 3
numbers1To10WithMissing = np.array([1,2,3,4,5,7,8,9,10])
nowTotal = np.sum(numbers1To10WithMissing)
expectedTotal = 10 * 11 / 2
print("Missing number: ", expectedTotal - nowTotal)

