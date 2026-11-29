def is_palindrome(s):
    rev = ""
    for ch in s:
        rev = ch + rev
    return s == rev

print("madam:", is_palindrome("madam"))
print("hello:", is_palindrome("hello"))