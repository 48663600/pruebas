def reverse_string(s):
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return s[::-1]

def capitalize_string(s):
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return s.capitalize()