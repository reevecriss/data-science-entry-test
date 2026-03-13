def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """
    index = 0
    while index < len(lst):
        if lst[index] < 0:
            return lst[index]
        index += 1
    return "No negatives"


# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
list_1 = [3, 5, -1, 7, -2, 8]
scenario_1 = find_first_negative(list_1)
print(f"First negative: {scenario_1}")
# - [2, 10, 7, 0]
list_2 = [2, 10, 7, 0]
scenario_2 = find_first_negative(list_2)
print(f"First negative: {scenario_2}")
