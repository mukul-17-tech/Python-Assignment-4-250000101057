def max_of_three(a, b, c):
    if a > b:
        if a > c:
            return a
        return c
    else:
        if b > c:
            return b
        return c

print("Greatest:", max_of_three(12, 56, 34))