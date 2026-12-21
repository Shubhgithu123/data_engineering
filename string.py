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

s1 = input('Enter a string :')
reversed_str = s1[::-1]

if s1 == reversed_str : 
    print('Yes it is a palindrome string')
else : 
    print('No it is not a palindrome string')

