def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # Rule 1: 2 to 6 characters
    if len(s) < 2 or len(s) > 6:
        return False
    # Rule 2: starts with two letters
    if not s[0].isalpha() or not s[1].isalpha():
        return False
    # Rule 3: letters and digits only
    if not s.isalnum():
        return False
    # Rule 4: digits only at the end, and the first digit not 0
    seen_digit = False
    for ch in s:
        if ch.isdigit():
            if not seen_digit and ch == "0":
                return False
            seen_digit = True
        elif seen_digit:
            return False
    return True


main()
