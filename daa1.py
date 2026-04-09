def is_palindrome(word):
    return word == word[::-1]

def first_palindrome(words):
    for word in words:
        if is_palindrome(word):
            return word
    return ""

words = ["abc", "car", "ada", "racecar", "cool"]

result = first_palindrome(words)

if result:
    print(result)
else:
    print("")
