# Deep Thought: adapted from Harvard CS50P
# The Answer to Life, the Universe and Everything

answer = input("What is the Answer? ")

answer = answer.strip().lower()
if answer == "42" or answer == "forty-two" or answer == "forty two":
    print("Yes")
else:
    print("No")
