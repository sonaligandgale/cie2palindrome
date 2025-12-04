import sys

text = "madam"

if len(sys.argv) == 2:
    text = sys.argv[1]
    print("User provided input string:")
else:
    print("No parameter given - using default value:")

normalized = text.replace(" ", "").lower()

if normalized == normalized[::-1]:
    result = "Palindrome"
else:
    result = "Not a Palindrome"

print("Input String :", text)
print("Result       :", result)
