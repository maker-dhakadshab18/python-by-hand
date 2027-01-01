
def is_palindrome(word):
    word = word.lower()
    for i in range(len(word)//2):
        if word[i] != word[-(i + 1)]:
            return False
    return True
        

print(is_palindrome("level"))
print(is_palindrome("chai"))
