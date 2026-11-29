def largest(lst):
    big = lst[0]
    for n in lst:
        if n > big:
            big = n
    return big

print("Largest:", largest([45, 12, 89, 3, 67]))