import numpy as np
data_type = [('name', 'U10'), ('class', int), ('height', float)]
students_details = [('James', 5, 48.5), ('Neil', 6, 52.5), ('Paul', 5, 42.10), ('Pit', 5, 40.11)]

students = np.array(students_details, dtype=data_type)
print("Original array: ")
print(students)
print("Sort by height")
print(np.sort(students, order='height'))

