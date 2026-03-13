def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    if not isinstance(s, str):
        return None
    return s[::-1]


# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
string1 = "Hello World"
reversed_string1 = string_reverse(string1)
print(f"Original: {string1}, Reversed: {reversed_string1}")
# - "Python"
string2 = "Python"
reversed_string2 = string_reverse(string2)
print(f"Original: {string2}, Reversed: {reversed_string2}")