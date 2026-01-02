def test(lst):
    result = {}
    for item in lst:
        result[item[0]] = item[1:]
    return result

students = [
[1, 'Jean Castro', '5'],
[2, 'Lula Powell', '5'],
[3, 'Brian Howell', '6'],
[4, 'Lynne Foster', '6'],
[5, 'Zachary Simon', '7']
]

print("\nOriginal list of lists:")
print(students)
print("\nConverted lists to a dictionary:")
print(test(students))