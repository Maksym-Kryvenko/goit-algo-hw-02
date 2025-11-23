# Task 2

# You need to write a function that takes a string as an input parameter,
# adds all of its characters to a two-way queue ( dequefrom a module collectionsin Python),
# and then compares the characters from both ends of the queue to determine
# whether the string is a palindrome. The program should correctly handle both even
# and odd-numbered strings, and be case-insensitive and whitespace-insensitive.

from collections import deque
import re

while True:
    input_string = input("Enter a string to check for palindrome (or 'q' to quit): ")
    if input_string.lower() == "q":
        break
    input_string_cleaned = re.sub(r"\s+", "", input_string).casefold()

    char_deque = deque(input_string_cleaned)
    is_palindrome = True
    while len(char_deque) > 1:
        if char_deque.popleft() != char_deque.pop():
            is_palindrome = False
            break

    if is_palindrome:
        print(f"'{input_string}' is a palindrome.")
    else:
        print(f"'{input_string}' is not a palindrome.")
