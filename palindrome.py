from collections import deque


def is_palindrome(string):
    string_deque = deque(filter(str.isalnum, string.lower()))

    while len(string_deque) > 1:
        if string_deque.popleft() != string_deque.pop():
            return False

    return True


print(is_palindrome('А роза упала на лапу Азора!'))
print(is_palindrome('Я несу гусеня'))
print(is_palindrome('Кит на морі романтик'))
print(is_palindrome('Python'))