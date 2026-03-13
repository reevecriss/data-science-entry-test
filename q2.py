def find_and_replace(lst, find_val, replace_val):
    """
    Task 1
    - Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and replaces them with another value (replace_val).
    - lst must be a list.
    - Return the modified list.
    """
    for i in range(len(lst)):
        if lst[i] == find_val:
            lst[i] = replace_val
    return lst


# Task 2
# Invoke the function "find_and_replace" using the following scenarios:
# - [1, 2, 3, 4, 2, 2], 2, 5
list1 = [1, 2, 3, 4, 2, 2]
scenario_1 = find_and_replace(list1, 2, 5)
print(f"Scenario 1: {scenario_1}")
# - ["apple", "banana", "apple"], "apple", "orange"
list2 = ["apple", "banana", "apple"]
scenario_2 = find_and_replace(list2, "apple", "orange")
print(f"Scenario 2: {scenario_2}")
