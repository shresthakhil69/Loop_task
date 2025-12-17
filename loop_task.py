# 1. Write a Python script using a for loop and the range() function to iterate through the numbers from 1 up to and including 5.
for i in range(1,6):
    if i%2==0:
        print(f"Number {i} is even")
    else:
        print(f"Number {i} is odd")


# 2. Write a Python script that uses a for loop to calculate the sum of all elements in the given list.
list = [10,20,30,40]
sum = 0
for i in list:
    sum +=i
    print(f"Added {i}. Running total is {sum}.")
    
print( f"Total Sum: {sum}")

# 3. Write a program that uses a for loop to iterate through the list student_names = ["Ram", "Hari", "Sita"] and 
# prints a personalized message for each student in the format 'Hi [Name], your course approval is ready!'. 
# Include the header ' --- Email Greetings Generated ---' before the loop.
student_names = ["Ram", "Hari", "Sita"]
print( ' --- Email Greetings Generated ---')
for i in student_names:
    print(f"H! {i},")
    print("your course approval is ready!")


# 4. write a program that iterates through the list of chapter page counts [45, 30, 50, 40] and (starting the count at 1) 
# to print a message for each chapter in the format: 
# 'Chapter [Number] has [Pages] pages.'. Include the header '--- Book Chapter Summary ---'."
print('--- Book Chapter Summary ---')
page_counts= [45, 30, 50, 40]
count = 1
for i in page_counts:
        print(f'Chapter {count} has {i} pages.')
        count+=1


# 5. Write a Python script to calculate the product (multiplication) of all numeric elements in a given list. given list=[4,5,3,2]
mul=[4,5,3,2]
product = 1 
for i in mul:
     product = product*i

print((product))

# 6. multiplication table of a given number.
number= 11
for i in range(number):
    print(f"{1+i}X{number} = {(1+i)*number}")


# 7. You are given a list of student records, where each record is a dictionary containing the 
# student's name and their math grade.
students = [
    {"name": "ram", "math_grade": 43},
    {"name": "hari", "math_grade": 65},
    {"name": "sita", "math_grade": 90}
]

for student in students:
    if student["math_grade"] >= 70:
        student["status"] = "Approved"
    else:
        student["status"] = "Rejected"

print(students)

# 8.  You have two lists of numbers, and you need to find out which numbers appear in both lists. 
n = [1,2,3,4,5]
nn = [2,4,5,6,7]
common =[]
for i in n:
    if i in nn:
        common.append(i)
    

print(common)


# 9. Given list is lst=[1,2,3,4] but print 1 and 4 only 
lst=[1,2,3,4]
for i in lst:
    if i ==1:
        print(i)
    elif i ==4:
        print(i)
   
# 10. Given list is lst=[1,2,3,4] but print 1 2 and 4 only 
lst=[1,2,3,4]
for i in lst:
    if i ==1:
        print(i)
    elif i ==2:
        print(i)
    elif i ==4:
        print(i)
        

# 11. Given list is [1,2,3,4] but expected output is [1,"a",2,4]
lst = [1,2,3,4]
for i in range(len(lst)):
    if lst[i] == 2:
        lst[i] = 'a'
    if lst[i] == 3:
        lst[i] = 2
print(lst)

# 12. Given list is [1,2,3,4,5] separate the elements into odd and even categories.
lst = [1,2,3,4,5]
even = []
odd = []
for i in lst:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print(f"Even categories:{even}")
print(f"Odd categories:{odd}")

# 13. Write a program to determine whether a given number is a prime number.
n = int(input("Enter number: "))
if n == 0 or n<0:
    print("Input is less than zero.")
for i  in range(2,n):
    if n%1==0:
        print("NOt a prime number")
        break
    else:
        print("prime number")
# 14. Given list is [1,2,3,4,"a","b"] append each elements datatypes to separate lists.
lst = [1,2,3,4,"a","b"]
integer = []
string = []
for i in lst:
    if isinstance(i , int):
        integer.append(i)
    else:
        string.append(i)
print(integer)
print(string)

# 15. Python program that accepts a string and calculate the number of digits and letters
name = "1akhil23"
intger = []
letter = []
for i in range(len(name)):
    if isinstance (name[i], int):
        intger.append(name[i])
    elif isinstance (name[i], str):
        letter.append(name[i])
print(f'The number of digits are {len(intger)}')
print(f'The number of letters are {len(letter)}')

# 16. Python program to check the validity of username and password input by users

for i in range(1,4):
    username = input("Enter your username: ")
    password = (input("Enter your password: "))      
    if username == "softwarica" and password == "123":
        print("Welcome")
        break        
    elif username =="sofwarica" or password != '123':
        print(f"{i} Attempted failed")
    
    elif username !="sofwarica":
        print(f"{i} Attempted failed")
    
# 17. program to print the given number is odd or even
lst = int(input("enter a number: "))
even = []
odd = []
for i in lst:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print(f"Even categories:{even}")
print(f"Odd categories:{odd}")

# 18. factorial of a given number
n = 5
factorial =1
for i in range(n):
    factorial += factorial*i
print(f"The factorial of {n} is {factorial}")

# 19. Print multiplication table of  1,2,3,4,5,6,7,8 

for num in range(1, 9):  
    print(f"--- Multiplication Table for {num} ---")
   
    for i in range(1, 11): 
        product = num * i
        print(f"{num} x {i} = {product}")
    

# 20. Given list is lst=[1,2,3,4] but print 1 and 2 only
lst=[1,2,3,4]
for i in lst:
    if i ==1:
        print(i)
    elif i ==2:
        print(i)

# 21. Python program to calculate the sum of all the odd numbers within the given range.
start = int(input("Enter start number: "))
end = int(input("Enter end number: "))

sum_odd = 0
for i in range(start, end + 1):
    if i % 2 != 0:
        sum_odd += i
print("Sum of odd numbers:", sum_odd)

# 22. Python program to calculate the sum of all the even numbers within the given range.
start = int(input("Enter start number: "))
end = int(input("Enter end number: "))

sum_even = 0
for i in range(start, end + 1):
    if i % 2 == 0:
        sum_even += i
print("Sum of even numbers:", sum_even)

# 23. Python program to count the space of a given string
text = input("Enter a string: ")

count = 0
for i in text:
    if i == " ":
        count += 1
print("Number of spaces:", count)

# 24. given list is [1,2,3,4] but expected output is [1,8,27,64]
nums = [1, 2, 3, 4]
result = []

for n in nums:
    result.append(n ** 3)

print(result)

# 25. reverse of a string a="programming". 
a = "programming"
rev = ""

for i in a:
    rev = i + rev
print("Reversed string:", rev)

# 26. Place a break statement in the for loop so that it prints from 0 to 7 only (including 7). Given range(50)
for i in range(50):
     print(i)
     if i ==7:
          break

# 27. Write a for loop that iterates through a string and prints every letter.
name = "softwarica"
for i in range(len(name)):
     print(name[i])

# 28. Write a for loop which print "Hello!, " plus each name in the list. i.e.: "Hello!, Ram". Hint a=["ram","shyam",1,2]
#  expected output:  Hello!ram Hello!shyam
a=["ram","shyam",1,2]
for i in a:
     if i==str(i):
         print(f"Hello!, {i}")

 
# 29. Using a for loop and .append() method append each item with a Dr. prefix to the lst. Hint a=["ram","shyam"] expected output:  ['Dr.ram', 'Dr.shyam','Dr.1','Dr.2']
a = ["ram", "shyam", 1, 2]
lst = []

for i in a:
    lst.append("Dr." + str(i))

print(lst)

# 30. Write a for loop which appends the square of each number to the new list.
nums = [1, 2, 3, 4, 5]
new_list = []

for n in nums:
    new_list.append(n * n)

print(new_list)

# 31. Write a for loop using an if statement, that appends each number to the new list if it's positive. given lst1=[111, 32, -9, -45, -17, 9, 85, -10]
lst1 = [111, 32, -9, -45, -17, 9, 85, -10]
new_list = []

for n in lst1:
    if n > 0:
        new_list.append(n)

print(new_list)

# 32. Write a Python program that prints all the numbers from 0 to 6 except 3 and 6. given list=[0,1,2,3,4,5,6]
lst1 = [111, 32, -9, -45, -17, 9, 85, -10]
new_list = []

for n in lst1:
    if n > 0:
        new_list.append(n)

print(new_list)

# 33. Write a for loop which appends the type of each element in the first list to the second list.
lst1 = [1, "ram", 2.5, True]
lst2 = []

for i in lst1:
    lst2.append(type(i))

print(lst2)

# 34. Use else block to display a message “Done” after successful execution of for loop.
for i in range(5):
    print(i)
else:
    print("Done")

# 35. Write a for loop statement to print the following series: 
for i in range(105, 0, -7):
    print(i, end=" ")

# 36. removal bad characters from the given string. Given bad_chars = [';', ':', '!', "*"], string = "py;th* o:n ! ;py * t*h:o !n".  Expected output = pythonpython
bad_chars = [';', ':', '!', "*"]
string = "py;th* o:n ! ;py * t*h:o !n"
result = ""

for ch in string:
    if ch not in bad_chars and ch != " ":
        result += ch

print(result)

# 37. Python program to count the number of even and odd numbers from a series of numbers.  
nums = [1, 2, 3, 4, 5, 6, 7]
even = 0
odd = 0

for n in nums:
    if n % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even:", even)
print("Odd:", odd)

# 38. Write a for loop to find the sum of all multiples of 3 or 5 below a given number range from 3 to 99.
total = 0

for i in range(3, 100):
    if i % 3 == 0 or i % 5 == 0:
        total += i

print("Sum:", total)

# 39. Write a for loop to find the sum of even and odd numbers separately in a range from 1 to 100.
even_sum = 0
odd_sum = 0

for i in range(1, 101):
    if i % 2 == 0:
        even_sum += i
    else:
        odd_sum += i

print("Even Sum:", even_sum)
print("Odd Sum:", odd_sum)

# 40. program to check given number is palindrome or not
num = input("Enter number: ")
rev = ""

for ch in num:
    rev = ch + rev

if num == rev:
    print("Palindrome")
else:
    print("Not Palindrome")

# 41. program to check given number is armstrong or not
num = int(input("Enter number: "))
temp = num
digits = len(str(num))
total = 0

for d in str(num):
    total += int(d) ** digits

if total == num:
    print("Armstrong number")
else:
    print("Not Armstrong number")

# 42. Write a for loop that removes all vowels (a, e, i, o, u) from a string.
s = "programming"
result = ""

for ch in s:
    if ch not in "aeiouAEIOU":
        result += ch

print(result)
        