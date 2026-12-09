def is_valid_in(s):
    # 2 letters, 2 digits, 1 or 2 letters, then 4 digits, all capitals
    if len(s) not in (9, 10):
        return False
    letters_mid = len(s) - 8
    state, district = s[:2], s[2:4]
    series, number = s[4:4 + letters_mid], s[4 + letters_mid:]
    if not (state.isalpha() and state.isupper()):
        return False
    if not district.isdigit():
        return False
    if not (series.isalpha() and series.isupper()):
        return False
    if not (number.isdigit() and len(number) == 4):
        return False
    return True


if __name__ == "__main__":
    for plate in ["MH02AB1234", "MH02A1234", "MH2AB1234", "DL03C1234", "MH02ABC1234"]:
        print(plate, is_valid_in(plate))
