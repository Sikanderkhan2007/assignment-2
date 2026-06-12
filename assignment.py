# 1. Tuple Operations
my_tuple = (10, 20, 30, 40, 50)

print("First element:", my_tuple[0])
print("Last element:", my_tuple[-1])
print("Length of tuple:", len(my_tuple))
print("Elements from index 1 to 3:", my_tuple[1:4])

print("\n" + "-"*40)

# 2. Fruits Tuple
fruits = ("apple", "banana", "mango", "orange")

print("Second fruit:", fruits[1])
print("Last two fruits:", fruits[-2:])
print("Total number of fruits:", len(fruits))

print("\n" + "-"*40)

# 3. Set Operations
numbers = {10, 20, 30, 40, 50}

print("Complete set:", numbers)
print("Length of set:", len(numbers))
print("Is 30 present?", 30 in numbers)

print("\n" + "-"*40)

# 4. Union and Intersection of Sets
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print("Union:", set1.union(set2))
print("Intersection:", set1.intersection(set2))

print("\n" + "-"*40)

# 5. Dictionary and List Operations

student = {
    "name": "Kriti",
    "age": 20,
    "course": "Python"
}

print("Complete dictionary:", student)
print("Student name:", student["name"])
print("Student age:", student["age"])
print("Student course:", student["course"])

numbers = [12, 45, 7, 23, 56, 89, 34]

largest = max(numbers)
smallest = min(numbers)

unique_numbers = list(set(numbers))
unique_numbers.sort(reverse=True)
second_largest = unique_numbers[1]

print("Largest element:", largest)
print("Second largest element:", second_largest)
print("Smallest element:", smallest)

print("\n" + "-"*40)

# 6. Reverse List Without reverse()

arr = [10, 20, 30, 40, 50, 60]

def reverse_list(lst):
    return lst[::-1]

print("Original list:", arr)
print("Reversed list:", reverse_list(arr))

print("\n" + "-"*40)

# 7. Tuple Calculations

data = (5, 10, 15, 20, 25, 30, 35)

count = 0
for num in data:
    if num % 5 == 0:
        count += 1

total = sum(data)
average = total / len(data)

print("Elements divisible by 5:", count)
print("Sum of elements:", total)
print("Average:", average)

print("\n" + "-"*40)

# 8. Student Marks Dictionary

students = {
    "Aman": 78,
    "Riya": 92,
    "Kriti": 88,
    "Rahul": 95
}

highest_student = max(students, key=students.get)
lowest_student = min(students, key=students.get)

print("Highest marks:", highest_student, "-", students[highest_student])
print("Lowest marks:", lowest_student, "-", students[lowest_student])

print("Students scoring more than 85 marks:")
for name, marks in students.items():
    if marks > 85:
        print(name, ":", marks)

print("\n" + "-"*40)

# 9. Frequency of Elements

def count_frequency(arr):
    freq = {}

    for item in arr:
        freq[item] = freq.get(item, 0) + 1

    for key, value in freq.items():
        print(f"{key} -> {value} times")

arr1 = [1, 2, 2, 3, 1, 4, 2]

print("Frequency of elements:")
count_frequency(arr1)

print("\n" + "-"*40)

# 10. Find Duplicate Elements

def find_duplicates(arr):
    seen = set()
    duplicates = set()

    for item in arr:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)

    print("Duplicate elements are:")
    for item in duplicates:
        print(item)

arr2 = [10, 20, 30, 20, 40, 10, 50, 30]

find_duplicates(arr2)