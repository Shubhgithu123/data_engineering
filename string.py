# w.a.p to read a string then display only vowels
# s1 = input('Enter any Sttring :')

# for i in s1 :
#     if ( i == 'a'or i == 'e' or i == 'i' or i == 'o' or i == 'u'):
#         print(i)

# or

# for i in s1 :
#     if i in 'aeiou':
#         print(i,end=' ')

# s1 = input('Enter any Sttring :')
# upper = 0
# lower = 0
# for i in s1 :
#     if i >= 'A' and i<= 'Z':
#         upper += 1
#     else :
#         lower += 1

# print(upper)
# print(lower)


# w.a.p to read a t]string and then check whether it is a palindrome

# s1 = input('Enter a string :')
# reversed_str = s1[::-1]

# if s1 == reversed_str : 
#     print('Yes it is a palindrome string')
# else : 
#     print('No it is not a palindrome string')



# email = 'shubham@ibm.com'
# c = email.endswith('tcs.com')
# print(c)



# w.a.p to read employee mail id then display only name of that emplyoyee

# s1 = input('Enter your email')

# s2 = s1.split('@')

# print(s2[0])


# w.a.p to read password then check password is valid or invalid
# -->password should be min 8 char and max 12 characters required
# --> In password at least 1 - lower , 1 upper , 1 digit and 1 symbol required

# password = input('Enter your password:')
# l = 0 
# u = 0
# d = 0
# s = 0

# if len(password) >= 8 and len(password) <= 12 :

#     for i in password :
#         if i.islower() :
#             l += 1
#         elif i.isupper():
#             u += 1
#         elif i.isdigit():
#             d += 1
#         else:
#             s += 1
#     print(l,"",u,"",d)

#     if(l>=1 and u>=1 and d >= 1 and s>0):
#         print("It is valid password")
#     else:
#         print('password must contain atleast 1 lower ,1 upper ,1 digit. It is not valid password')

# else:
#     print('password shuoud be greater or equal to 8 and less equal to 12 characters')


# Practice Problem: Write a program to create a new string made of an input string’s first, middle, and last characters.
# Given Input: str1 = "James"

# Expected Output: Jms

# str1 = 'James'

# s1 = str1[0]
# s2 = str1[len(str1) // 2]
# s3 = str1[len(str1) - 1]

# res = s1 + s2 + s3

# print(res)

# Write a program to create a new string made of the middle three characters of an input string of odd length.
# Given Input: str1 = "JhonDipPeta"

# Expected Output: Dip

# str = 'JhonDipPeta'
# middle  = int(len(str)/2)

# res = str[middle - 1:middle+2]

# print(res)


# Append new string in the middle of a given string
# Practice Problem: Given two strings, s1 and s2, create a new string by appending s2 in the middle of s1.

# Given Input: s1 = "Ault" s2 = "Kelly"

# Expected Output: AuKellylt


# s1 = 'Ault'
# s2 = 'Kelly'

# l1 = s1[0:2]
# l2= s1[2:4]

# res = l1+s2+l2

# print(res)

# Practice Problem: Given two strings, s1 and s2, create a new string from the first, middle, and last characters of each input string.

# Given Input: s1 = "America" s2 = "Japan"

# Expected Output: AJrpan


# s1 = 'America'
# s2 = 'Japan'

# first_ch = s1[0]
# middle_ch = s1[int(len(s1)/2)]
# last_ch = s1[len(s1)-1]

# first_ch2 = s2[0]
# middle_ch2 = s2[int(len(s2)/2)]
# last_ch2 = s2[len(s2)-1]

# print(first_ch+first_ch2+middle_ch+middle_ch2+last_ch+last_ch2)


# Reverse a given string
# Practice Problem: Write a program to reverse a given string.

# Given Input: str1 = "PYnative"

# Expected Output: evitanYP


# str1 = "PYnative"

# print(str1[::-1])

# split a string on hyphens
# Practice Problem: Write a program to split a given string on hyphens and display each substring.

# Given Input: str1 = "Emma-is-a-data-scientist"

# Expected Output:

# Displaying each substring: 
# Emma
# is
# a
# data
# scientist

# str1 = "Emma-is-a-data-scientist"

# res = str1.split('-')
# print(res)
# for i in res:
#     print(i)


#  Write a program to find the total count of the substring “USA” in a given string, ignoring the case (i.e., both “usa” and “USA” should be counted).

# str1 = "Welcome to USA. usa awesome, isn't it ?"
# sub_str = 'USA'
# res = str1.lower()

# c = res.count(sub_str.lower())

# print(c)

#  Write a program to check if two strings are balanced. For example, strings s1 and s2 are balanced if all the characters in s1 are present in s2. The character’s position doesn’t matter.
# Given Input:
# Case 1: s1 = "yn", s2 = "PyNative"
# Case 2: s1 = "ynf", s2 = "PyNative"
# Expected Output:
# Case 1: True
# Case 2: False


s1 = 'yyn' 
s2 = 'PYTHON'

res = s2.lower()

length = len(s1)
c = 0
for i in s1 :
    if i in res :
        c += 1
    else : 
        print(f"{i} does not exists in {s2}")

if(c >= length):
    print('True')
else:
    print('False')










