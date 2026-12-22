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

password = input('Enter your password:')
l = 0 
u = 0
d = 0
s = 0

if len(password) >= 8 and len(password) <= 12 :

    for i in password :
        if i.islower() :
            l += 1
        elif i.isupper():
            u += 1
        elif i.isdigit():
            d += 1
        else:
            s += 1
    print(l,"",u,"",d)

    if(l>=1 and u>=1 and d >= 1 and s>0):
        print("It is valid password")
    else:
        print('password must contain atleast 1 lower ,1 upper ,1 digit. It is not valid password')

else:
    print('password shuoud be greater or equal to 8 and less equal to 12 characters')






