# Task 3 (optional task)

# In many programming languages, we deal with expressions separated
# by delimiter characters, such as parentheses ( ), square brackets [ ], or curly brackets { }.

# Write a program that reads a string with a sequence of delimiter characters,
# such as , ( ) { [ ] ( ) ( ) { } } }and provides an appropriate message when the delimiters are symmetric,
# asymmetric, such as ( ( ( ), or when delimiters of different types are paired, such as ( }.


# Example of expected result:

# ( ){[ 1 ]( 1 + 3 )( ){ }}: Symmetric
# ( 23 ( 2 - 3);: Asymmetric
# ( 11 }: Asymmetric


def check_delimiters(expression):
    __stack = []
    __map = {")": "(", "}": "{", "]": "["}
    for char in expression:
        if char in __map.values():
            __stack.append(char)
        elif char in __map.keys():
            if not __stack or __stack.pop() != __map[char]:
                return "Asymmetric"
    return "Symmetric" if not __stack else "Asymmetric"


while True:
    user_input = input("Enter an expression with delimiters (or 'q' to quit): ")
    if user_input.lower() == "q":
        break
    result = check_delimiters(user_input)
    print(f"{user_input}: {result}")
