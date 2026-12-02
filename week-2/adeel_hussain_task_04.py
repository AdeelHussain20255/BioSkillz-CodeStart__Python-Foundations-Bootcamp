# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 04: Lists & Tuples (Session 04)
# ============================================================
#
#  Name            : Adeel Hussain
#  GitHub username : adeelhussain20255
#  Date            : 11/27/2026
#  ⚠ BEFORE YOU START
#  Practise the Session 04 examples and the Week 2 Reference
#  Guide first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_04.py   (no spaces)
#                    e.g. ali_raza_task_04.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 27 November 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================


# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# Write your prediction for each snippet. Then copy the code
# below, run it, and check.
#
# 1)  nums = [3, 1, 2]
#     nums.append(5)
#     print(nums)
#     My prediction: [3, 1, 2, 5]
#
# 2)  print([10, 20, 30, 40][1:3])
#     My prediction: [20, 30]
#
# 3)  a = [1, 2]
#     b = a
#     b.append(3)
#     print(a)
#     My prediction: [1, 2, 3]  (b and a are points to same memory address)
#
# 4)  x = [5, 2, 8]
#     print(x.sort())
#     My prediction: None  (sort() changes the list but returns None)
#
# 5)  t = (5,)
#     print(type(t))
#     My prediction: <class 'tuple'>
#
# 6)  print(len([[1, 2], [3, 4]]))
#     My prediction: 2
#===========================================================
# Your code goes here:
#===========================================================
nums = [3, 1, 2]
nums.append(5)
print(nums)                         # 1

print([10, 20, 30, 40][1:3])        # 2

a = [1, 2]
b = a
b.append(3)
print(a)                            # 3

x = [5, 2, 8]
print(x.sort())                     # 4

t = (5,)
print(type(t))                      # 5

print(len([[1, 2], [3, 4]]))        # 6
#===========================================================
#===========================================================
# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
# This program should add 88 and 50 to the list, print the
# last mark, print the sorted list, and then try to change a
# point. It has 4 bugs.
#
#     marks = [72, 95, 64]
#     marks.append(88, 50)
#     print("Last:", marks[5])
#
#     best = marks.sort()
#     print("Sorted:", best)
#
#     point = (3, 4)
#     point[0] = 5
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.
#===========================================================
# Your code goes here:
#===========================================================
marks = [72, 95, 64]
marks.extend([88, 50]) # append only takes one value at each iteration so we use extend instead
print("Last:", marks[-1]) # the last index is (4 or -1) not 5

marks.sort() # we either use "best = sorted(marks)" function to do this, or we remove the assignment part. cuz sort returns none so here none is stored in best not the sorted list
print("Sorted:", marks) # print marks here 

point = (3, 4) # tuples are immutable
point_list = list(point) # type cast tuple --> list
point_list[0] = 5        # now replace the the value at index zero 
point = tuple(point_list)# type cast back list --> tuple

print(point)
#===========================================================
#===========================================================
# ------------------------------------------------------------
# Exercise 3: To-do list manager
# ------------------------------------------------------------
# Write a program with a menu that repeats (while True):
#   1. Add a task      -> ask for a task and append it
#   2. Remove a task   -> ask for a task and remove it
#                         (print a message if it isn't there)
#   3. Show tasks      -> print each task with its number
#   4. Quit            -> break
#
# Example:
#   1) Add  2) Remove  3) Show  4) Quit
#   Choose: 1
#   Task: Practise loops
#   Choose: 3
#   1. Practise loops
#
#===========================================================
# Your code goes here:
#===========================================================
task = []

while True:
    choose = input("1) Add  2) Remove  3) Show  4) Quit Choose: ")

    if choose == "1":
        add = input("Task: ")
        task.append(add)

    elif choose == "2":
        remove = input("Task to remove: ")

        if not remove.isdigit():
            print("Please enter a valid number.")
        else:
            remove = int(remove)
            
            if 1 <= remove <= len(task):
                remove_task = task.pop(remove - 1)
                print(f"'{remove_task}' removed!")
            else:
                print("Task not found! Enter a valid Task number")

    elif choose == "3":
        if len(task) == 0:
            print("The To-do list is empty.")
        else:
            for k in range(len(task)):
                print(f"{k+1}. {task[k]}")
                
    elif choose == "4":
        print("Goodbye!")
        break
        
    else:
        print("Please enter a valid option.")
#===========================================================
#===========================================================
# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: List explorer
# ------------------------------------------------------------
# Ask the user to type 5 numbers on ONE line, separated by
# spaces. Turn them into a list of integers, then print:
#   - the sorted list
#   - the sum, the average, the largest and the smallest
#
# Example:
#   Enter 5 numbers: 12 5 30 8 20
#   Sorted : [5, 8, 12, 20, 30]
#   Sum    : 75
#   Average: 15.0
#   Largest: 30
#   Smallest: 5
#
# Hint: input().split() gives a list of strings. Use a loop
# with int() and append() to build a list of numbers.
#
#===========================================================
# Your code goes here:
#===========================================================
num = input("Enter 5 numers: ")
sNum = num.split(" ")

total = 0
listNum = []

for i in sNum:
    listNum.append(int(i))


largest = listNum[0]
smallest = listNum[0]

for j in listNum:
      total += j

      if j > largest:
        largest = j

      if j < smallest:
            smallest = j

listNum.sort()
average = total / len(listNum)
print(f"Sorted: {listNum}\nSum: {total}\nAverage: {average}\nLargest: {largest}\nSmallest: {smallest}")

#===========================================================
#===========================================================
# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# Write your prediction first, then run the code to check.
# If your prediction was wrong, write one line explaining why.
#
# 1)  print([1, 2, 3] * 2)
#     My prediction: [1, 2, 3, 1, 2, 3] --> any data type multiplied by a interger multiples that valuse that many time like writing em that many times
#
# 2)  x = [4, 7, 1]
#     x.insert(1, 9)
#     print(x)
#     My prediction: [4, 9, 7, 1]
#
# 3)  y = [1, 2, 2, 3]
#     y.remove(2)
#     print(y)
#     My prediction: [1, 2, 3]  --> remove() deletes only the first 2 (value)
#
# 4)  print(sorted([3, 1, 2], reverse=True))
#     My prediction: [3, 2, 1] --> by default reverse is false, so this sorts the lost in decending order
#
# 5)  a, b, c = (1, 2, 3)
#     print(b)
#     My prediction: 2 --> a=1, b=2, c=3
#
# 6)  print(" ".join(["Code", "Start"])) --> ["Code", "Start"] is a list
#     My prediction: Code Start --> .join() is a string method that takes all the values from the list and comcines them into a string
#===========================================================
# Your code goes here:
#===========================================================
print([1, 2, 3] * 2)                # 1

x = [4, 7, 1]
x.insert(1, 9)
print(x)                            # 2

y = [1, 2, 2, 3]
y.remove(2)
print(y)                            # 3

print(sorted([3, 1, 2], reverse=True))  # 4

a, b, c = (1, 2, 3)
print(b)                            # 5

print(" ".join(["Code", "Start"]))  # 6
#===========================================================
#===========================================================
# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
# This program should add "zara" to the list, print every
# name in title case, remove "sara", and print the total.
# It has 4 bugs.
#
#     names = ["ali", "sara", "omar"]
#     names.add("zara")
#
#     for i in range(len(names) + 1):
#         print(names[i].title())
#
#     names.remove("Sara")
#     print("Total:", len(names)
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.
#===========================================================
# Your code goes here:
#===========================================================
names = ["ali", "sara", "omar"]
names.append("zara") # there is no such method as .add() in python, .append() is used to add values to list

for i in range(len(names)): # we dont need to do +1 the length of the list starts counting from 1 (not 0)
    print(names[i].title())

# or (does the same thing)

# for i in names:
#     print(i.title())

names.remove("Sara") # the 1st letter is uppercasen, 's' of sara should be lowercase 
print("Total:", len(names)) # missing closing parenthesis
#===========================================================
#===========================================================
# ------------------------------------------------------------
# Task 4: Remove duplicates (without sets)
# ------------------------------------------------------------
# Start with this list:
#     numbers = [3, 7, 3, 9, 7, 1, 3]
# Build a NEW list that keeps only the first copy of each
# number, in the original order. Use a loop and "not in".
#
# Expected output:
#   [3, 7, 9, 1]
#
# (In Session 05 you'll learn sets, which make this easier.)
#
#===========================================================
# Your code goes here:
#===========================================================
numbers = [3, 7, 3, 9, 7, 1, 3]
unique = []
for i in numbers:
    if i not in unique:
        unique.append(i)

unique[:]
#===========================================================
#===========================================================
# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Solve a small problem from YOUR field using lists or tuples.
# Choose ONE option (or create your own):
#
#   Option A: Codons
#     Ask for a DNA sequence (e.g. ATGGCCTAA). Split it into a
#     list of 3-letter codons using slicing in a loop, then
#     print the list and the number of codons.
#     Example: ['ATG', 'GCC', 'TAA'] -> 3 codons
#
#   Option B: Readings above a threshold
#     Store at least 6 lab readings in a list. Ask for a
#     threshold value and print a new list of the readings
#     above it, plus how many there are.
#
#   Option C: Your own idea
#     Any problem from your subject that uses a list or tuple.
#     Describe it in a comment first.
#===========================================================
# Your code goes here:
#===========================================================
dnaSeq = input("Enter the DNA Sequance: ").strip().upper()
listSeq = []

count = 0 # no need to use this we can just do len(listSeq) to get the count
# len(dnaSeq) - 2: stop 2 steps early so we don't grab a leftover 1 or 2 letter chunk at the end, remember it has 3 valuse to skip too
for i in range(0, len(dnaSeq) - 2, 3): 
    listSeq.append(dnaSeq[i:i+3])
    count += 1

print(f"{listSeq} --> {count} codons")
#===========================================================
#===========================================================
