 # 	Numeric Types (Integer & Float)
#1.	Write a script to calculate the area of a circle given a radius (use 3.14159).
PI = 3.14159
radius = float(input("Enter the radius of the circle: "))
# Calculate the area
area = PI * (radius ** 2)
print(f"The area of the circle with radius {radius} is: {area}")
#2.	Create a program that converts Celsius to Fahrenheit using the formula (C × 9/5) + 32.
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32

print(f"{celsius}°C is equal to {fahrenheit}°F")
#3.	Use the modulo operator (%) to check if a user-inputted number is even or odd.
number = int(input("Enter a number: "))

if number % 2 == 0:
      print(f"{number} is even.")
else:
    print(f"{number} is odd.")
#4.	Write a program that calculates the result of 210 without using the pow() function.
result = 2 ** 10
print(f"2 to the power of 10 is: {result}")
#5.	Take two float inputs and display only the integer part of their sum.
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

result = int(num1 + num2)

print(f"The integer part of the sum is: {result}")
#6.	Create a ”Tip Calculator”: Input the bill amount and percentage, then output the total.
bill = float(input("Enter the bill amount: "))
tip_percent = float(input("Enter the tip percentage: "))

tip_amount = bill * (tip_percent / 100)
total = bill + tip_amount

print(f"The total bill including tip is: {total:.22}")
#7.	Use round() to format the number 12.34567 to two decimal places.
number = 12.34567
rounded_number = round(number, 2)

print(rounded_number)
#8.	Write a script that swaps two integer variables without using a third temporary variable.
a = int(input("Enter first number (a): "))
b = int(input("Enter second number (b): "))

# Pythonic way using tuple unpacking
a, b = b, a

print(f"After swapping: a = {a}, b = {b}")
#9.	Calculate the floor division and the remainder of 100/7 in a single print statement.
print(f"Floor division: {100 // 7}, Remainder: {100 % 7}")
#10.	Ask a user for their birth year and calculate their age using the current year.
birth_year = int(input("Enter your birth year: "))
current_year = 2026
age = current_year - birth_year

print(f"You are (or will turn) {age} years old in {current_year}.")


#STRINGS
#1.	Reverse the string ”Python Programming” using slicing techniques.
text = "Python Programming"
reversed_text = text[::-1]

print(reversed_text)
#2.	Check if the word ”Logic” exists within the string ”Programming Logic is Fun”.
text = "Programming Logic is Fun"
exists = "Logic" in text

print(exists)
#3.	Convert the string ”nDejje uNiversitY” to all lowercase and then all uppercase
text = "nDejje uNiversitY"

print(text.lower())
print(text.upper())
#4.	Extract the first 5 characters and the last 5 characters of a 20-character string.
text = "ProgrammingIsReallyFun!" # Example 23-character string
first_five = text[:5]
last_five = text[-5:]

print(f"First 5: {first_five}")
print(f"Last 5: {last_five}")
#5.	Use the .replace() method to change all spaces in a sentence to underscores ( ).
sentence = "Python is a very fun language"
new_sentence = sentence.replace(" ", "_")

print(new_sentence)
#6.	Count how many times the letter ’a’ appears in the string ”banana”.
text = "banana"
count = text.count('a')

print(f"The letter 'a' appears {count} times.")
#7.	Create a program that checks if a string provided by the user is a palindrome.
word = input("Enter a string: ").lower()
is_palindrome = word == word[::-1]

print(f"Is it a palindrome? {is_palindrome}")
#8.	Concatenate three strings: ”Year”, ”2”, and ”Semester” with spaces in between.
str1 = "Year"
str2 = "2"
str3 = "Semester"

# Using simple concatenation
result = str1 + " " + str2 + " " + str3

print(result)
#9.	Split the string ”Civil,Mechanical,Electrical” into a list of three separate words.
text = "Civil,Mechanical,Electrical"
engineering_list = text.split(",")

print(engineering_list)
#10.	Use f-strings to print: ”The course code is [code] and the unit is [unit]”.
code = "CSC1201"
unit = "Structured Programming"

print(f"The course code is {code} and the unit is {unit}")


#Lists

#1.	Create a list of 5 course codes. Add a 6th code to the end using .append().
courses = ["CSC1101", "BIT1102", "DCS1103", "BCS1104", "ITE1105"]
courses.append("SWE1106")

print(courses)
#2.	Insert the string ”Engineering” at index 2 of an existing list.
departments = ["Science", "Arts", "Business", "Medicine"]
departments.insert(2, "Engineering")

print(departments)
#3.	Remove the 3rd element from a list using both pop() and remove().
# Using pop() to remove by index (3rd element is index 2)
list_a = ["Apple", "Banana", "Cherry", "Date", "Elderberry"]
popped_item = list_a.pop(2)
print(f"After pop(2): {list_a}")

# Using remove() to remove by value
list_b = ["Apple", "Banana", "Cherry", "Date", "Elderberry"]
list_b.remove("Cherry")
print(f"After remove('Cherry'): {list_b}")
#4.	Given nums = [10, 20, 30, 40, 50], change the value 30 to 35.
nums = [10, 20, 30, 40, 50]
nums[2] = 35

print(nums)
#5.	Sort a list of names in reverse alphabetical order.
names = ["Alice", "David", "Charlie", "Eve", "Bob"]
names.sort(reverse=True)

print(names)
#6.	Create a nested list representing a 2x2 matrix and access the element at row 1, column 0.
matrix = [[10, 20], [30, 40]]
element = matrix[1][0]

print(element)
#7.	Use list slicing to get the middle three elements of a 7-element list.
my_list = [10, 20, 30, 40, 50, 60, 70]
middle_three = my_list[2:5]

print(middle_three)
#8.	Find the maximum and minimum values in a list of integers without using a loop.
numbers = [45, 12, 89, 3, 27, 56]

max_val = max(numbers)
min_val = min(numbers)

print(f"Maximum: {max_val}, Minimum: {min_val}")
#9.	Combine two lists: [1, 2, 3] and [4, 5, 6] into one single list.
list1 = [1, 2, 3]
list2 = [4, 5, 6]

# Using the + operator
combined_list = list1 + list2

print(combined_list)
#10.	Clear all elements from a list so that it becomes empty [].
my_list = [1, 2, 3, 4, 5]
my_list.clear()

print(my_list)

#Dictionaries

#1.	Create a dictionary for a course with keys: ”code”, ”name”, and ”CU”.
course = {
    "code": "CS101",
    "name": "Introduction to Programming",
    "CU": 4
}
print(course)
#2.	Update the ”CU” value in your dictionary to a new number.
course["CU"] = 5

print(course)
#3.	Add a new key-value pair ”Lecturer”: ”Dr. Smith” to an existing dictionary.
course["Lecturer"] = "Dr. Smith"

print(course)
#4.	Use the .keys() and .values() methods to print all keys and values separately.
print(course.keys())
print(course.values())
# 5.	Check if the key ”Semester” exists in your dictionary using an if statement.
if "Semester" in course:
    print("Key exists!")
else:
    print("Key does not exist.")

# 6.	Remove a key from a dictionary using the del keyword.
del course["code"]
# 7.	Create a dictionary where the keys are numbers 1-5 and values are their squares.
squares = {x: x**2 for x in range(1, 6)}
# 8.	Merge two dictionaries: dictA = {’a’: 1} and dictB = {’b’: 2}.
dictA = {'a': 1}
dictB = {'b': 2}
dictA.update(dictB) # or merged = {**dictA, **dictB}
# 9.	Access a value safely using .get() so the program doesn’t crash if the key is missing.
val = course.get("Semester", "Not Found")
# 10.	Create a list of three dictionaries (like your course data) and print the ”name” of the second dictionary.
courses = [
    {"name": "Math", "CU": 3},
    {"name": "Physics", "CU": 4},
    {"name": "History", "CU": 2}
]
print(courses[1]["name"])

# Tuples and Sets
# 1.	Create a tuple with 4 elements and try to change the first element (observe the error).
my_tuple = (10, 20, 30, 40)
# my_tuple[0] = 100  # Raises TypeError: 'tuple' object does not support item assignment

# 2.	Unpack a tuple (101, "EMT") into two variables: id and code.
id, code = (101, "EMT")
# 3.	Convert a list [1, 2, 2, 3, 4, 4] into a set to remove duplicates.
my_list = [1, 2, 2, 3, 4, 4]
unique_set = set(my_list)
# 4.	Perform a union operation on two sets of integers.
set1 = {1, 2, 3}
set2 = {3, 4, 5}
union_set = set1 | set2
# 5.	Find the intersection (common elements) between two sets of student IDs.
ids1 = {101, 102, 103}
ids2 = {102, 103, 104}
common_ids = ids1 & ids2
# 6.	Check if a set is a subset of another set.
is_subset = {1, 2}.issubset({1, 2, 3})
# 7.	Find the length of a tuple containing 10 floating-point numbers.
floats = (1.1, 2.2, 3.3, 4.4, 5.5, 6.6, 7.7, 8.8, 9.9, 10.0)
print(len(floats))
# 8.	Convert a tuple to a list, add an item, and convert it back to a tuple.
tup = (1, 2, 3)
temp_list = list(tup)
temp_list.append(4)
new_tup = tuple(temp_list)
# 9.	Use a set to find the unique characters in the string ”MISSISSIPPI”.
unique_chars = set("MISSISSIPPI")
# 10.	Create a frozen set and explain why it is different from a regular set.
frozen = frozenset([1, 2, 3])

#  Advanced Nested Data Structure
# 1.	Deep Access: Write a print statement that accesses only the string ”ELE1201 Systems” from the courses data list using indices and keys.
print(courses_data[1]["courses"][1])
# 2.	Nested Loops: Write a nested for loop to print every individual course name in a single vertical column.
for entry in courses_data:
    for course in entry["courses"]:
        print(course)

# 3.	Conditional Counting: Iterate through the list and count how many total courses are offered in Year 1 across all semesters.
total_courses = 0
for entry in courses_data:
    if entry["year"] == 1:
        total_courses += len(entry["courses"])
print(f"Total courses: {total_courses}")
# 4.	Data Modification: Append a new course ”DME 1301 Workshop” to the courses list inside the dictionary where sem is 2.
courses_data[1]["courses"].append("DME 1301 Workshop")
# 5.	Dictionary Creation: Create a new dictionary from the list where the keys are the course codes (e.g., ”EMT1101”) and the values are the full course names.
course_dict = {}
for entry in courses_data:
    for course in entry["courses"]:
        code, name = course.split(" ", 1)
        course_dict[code] = name
# 6.	List Comprehension: Use a single line of code (list comprehension) to extract all year values into a new list called years list.
years_list = [entry["year"] for entry in courses_data]
# 7.	Filtering: Write a script that prints only the year and sem if the number of courses in that semester is greater than 5.
for entry in courses_data:
    if len(entry["courses"]) > 5:
        print(f"Year: {entry['year']}, Sem: {entry['sem']}")
# 8.	String Parsing: While looping, use the .split(" ", 1) method to separate the Course Code from the Course Name and print them as a tuple.
for entry in courses_data:
    for course in entry["courses"]:
        print(tuple(course.split(" ", 1)))
# 9.	Search Function: Write a function find course(code) that returns the Year and Semester of a course when given its code (e.g., ”ELE1201”).
def find_course(code):
    for entry in courses_data:
        for course in entry["courses"]:
            if course.startswith(code):
                return f"Year: {entry['year']}, Sem: {entry['sem']}"
    return "Course not found"
# 10.	Schema Update: Add a new key called "total  cu" to every dictionary in the list and initialize its value to 0.
for entry in courses_data:
    entry["total_cu"] = 0





