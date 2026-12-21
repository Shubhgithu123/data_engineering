# w.a.p to read age of a person then check person is eligible for vote or not

# age = int(input("Enter your age :"))
 
# if(age>=18):
#     print("eligible to vote")
# else : 
#     print("Not eligible to vote")

# print('Thank you')


# w.a.p to read three subject marks , now check student is pass or fail if pass then only calculate total , avg and print it total , avg
# otherwise print "better luck next time"

# one = int(input('enter marks of first subject : '))
# two = int(input('enter marks of second subject : '))
# three = int(input('enter marks of third subject : '))

# if (one >=35 and two >= 35 and three >= 35) :
#     print('You have passed')
#     total = one + two + three
#     avg = total / 3
#     print(f'total marks : {total} , average is : {avg}')
# else : 
#     print('better luck next time')

# w.a.p to read age of a person , then check what type of ticket they have to take

# age = int(input("Enter your age :"))

# if(age < 5):
#     print("No charges for ticket")
# elif(age>=5 and age<=12):
#     print("HALF ticket")
# elif(age>12):
#     print('Full ticket')
# print('thank you')

# w.a.p read any number then print 1 - one , 2 two , 3three for other numbers print msg as plz enter 1-3 only

# a = int(input("Enter number :"))

# if(a == 1) :
#     print('one')
# elif(a == 2) :
#     print('two')
# elif(a == 3) :
#     print('three')
# else:
#     print('plz enter only number between 1 - 3')

# print('1.Idly - 40.0 \n2.Dosa - 60.0 \n3.Vada - 100.0 \n4.Puri - 80.0')

# ch = int(input('Enter your choise :'))

# if(ch == 1):
#     itemname = 'Idly'
#     cost = 40.0
# elif(ch == 2):
#     itemname = 'Dosa'
#     cost = 60.0
# elif(ch == 3 ):
#     itemname = 'Vada'
#     cost = 100.0
# elif(ch == 4):
#     itemname = 'Puri'
#     cost = 80.0
# else : 
#     print('invalid order , please try again ')
#     exit(0) #program ends here itself


# print(f'Your item is :{itemname}')
# print(f'cost is {cost}')

# qty = int(input('enter quantity :'))

# billamt = cost * qty


# cgst = 2.5 
# sgst = 2.5

# cgstamount = billamt * cgst / 100
# sgstamount = billamt * sgst / 100

# finalbill = billamt + cgstamount + sgstamount

# print(f'bill amount : {billamt}')
# print(f'cgst amount : {cgstamount}')
# print(f'sgst amount : {sgstamount}')
# print(f'final bill : {finalbill}')


# nested if 

# w.a.p to read age of a person , if it is +ve number then only check person is eligible for vote or not

# age = int(input('enter your age :'))

# if(age>0): 
#     if(age>=18):
#         print('Your are eligible to vote')
#     else:
#         print('not eligible to vote')
# else:
#     print('enter valid input')

# print('1.Idly - 40\n2.Dosa - 60\n3.Vada - 100\n4.Puri - 80')

# ch = int(input('enter your choise :'))

# if(ch == 1):
#     itemname = 'Idly'
#     cost = 40
# elif( ch == 2) :
#     print('We also have :\n1.Plain Dosa\n2.Onion Dosa\n3.Masala dosa')
#     subch = int(input('enter your choise : '))
#     cost = 60
#     if(subch == 1):
#         itemname = 'Plain Dosa'
#     elif(subch == 2):
#             itemname = 'Onion Dosa'
#             # cost = 60
#     elif(subch == 3):
#             itemname = 'Masala Dosa'
#             # cost = 60
#     else:
#           print('enter valid input')
#           exit(0)
# elif(ch == 3):
#         itemname = 'Vada'
#         cost = 100
# elif(ch == 4):
#     itemname = 'Puri'
#     cost = 80
# else:
#       print('enter valid input')
#       exit(0)

# qty = int(input('Enter quantity :'))

# billamt = cost * qty

# cgst = 2.5
# sgst = 2.5

# cgstamt = billamt * cgst /100
# sgstamt = billamt * sgst /100

# finalbill = billamt + cgstamt +sgstamt


# print(f'Your order : {itemname}')
# print(f'Bill amount : {billamt}')
# print(f'sgst amount : {sgstamt}')
# print(f'cgst order : {cgstamt}')
# print(f'final bill : {finalbill}')

# looping statements 
# print only even numbers
# a = [8,5,12,10,9]

# for i in a :
#     if(i % 2 == 0):
#         print(i)

# count no. of even numbers 

# count = 0
# for i in a : 
#     if(i % 2 == 0):
#         count = count+1
# print(count)

# sum of all elements
# sum = 0
# for i in a : 
#     sum = sum + i

# print(sum)

# print biggest number
# max = 0
# max = a[0]
# for i in a :
#     curr = i
#     if(curr > max):
#         max = curr
 
# print(max)


# considea a = [12,8,-5,-2,10] , now find smallest number 
# a = [12,8,-5,-2,10] ;

# smallest = a[0]

# for i in a : 
#     curr = i
#     if(curr < smallest) :
#         smallest = curr

# print(smallest)


# w.a.p to read 3 subject marks now check students is pass od fail
# if pass then only calculate total avg and grade then print it
# avd>=70 --> Grade A
# avg b / w 60-70 --> Grade B
# avg b/w 50-60 --> Grade C
# otherwise --> Grade D

# Otherwise print message called better luck next time
# print('marks should be grater than 35 compulsary for each of the subject')
# one = int(input("Enter your subject one : "))
# two = int(input("Enter your subject two : "))
# three = int(input("Enter your subject three : "))

# if(one>=35 and two>=35 and three>=35):
#     total = one+two+three
#     avgmarks = (total) / 3
#     grade = ''
#     if(avgmarks > 70) :
#         grade = 'A'
#         print(f'Total Marks : {total} , Average of marks : {avgmarks} , Grade optained : {grade}')
#     elif(avgmarks > 60 and avgmarks <=70) :
#         grade = 'B'
#         print(f'Total Marks : {total} , Average of marks : {avgmarks} , Grade optained : {grade}')
#     elif(avgmarks >= 50 and avgmarks <=60) :
#         grade = ''
#         print(f'Total Marks : {total} , Average of marks : {avgmarks} , Grade optained : {grade}')
#     else : 
#         grade = 'D'
#         print(f'Total Marks : {total} , Average of marks : {avgmarks} , Grade optained : {grade}')
# else:
#     print('Better luck next time')



# range function range(start=0,stop,step=1)

# for i in range(1,6,1):
#     print(i)


# n = int(input('Enter a number :'))

# w.a.p to read n and print 1 to n numbers
# for i in range(1,n+1,1):
#     print(i,end='\t')

# w.a.p to read n value then find sun of 1 to n numbers
# sum = 0 
# for i in range(1,n+1,1):
#     sum = sum + i

# print(sum)

# w.a.p to read n value to print 1 to n and ount no. of even numbers

# n = int(input('Enter a number :'))

# count = 0
# for i in range(1,n+1):
#     if( i % 2 == 0):
#         count += 1

# print(f'count is :{count}')

# sumofeven = 0 
# sumofodd = 0

# for i in range(1,n+1):
#     if( i % 2 == 0):
#         sumofeven += i
#     else:
#         sumofodd += i

# print(f'sum of evens : {sumofeven}')
# print(f'sum of odds : {sumofodd}')


# w.a.p to read n value then print all divisors 

# n = int(input('Enter a number : '))

# for i in range(1,n+1) :
#     if( n % i == 0) :
#         print(i)

# w.a.p to read n value then check given number is prime number or not

# count = 0
# for i  in  range(1,n+1) :
#     if( n % i == 0):
#         count += 1 
#         print(i,end='\t')

# if(count == 2):
#     print(f"{n} is a prime number")
# else : 
#     print(f'{n} is not a prime number')


# w.a.p to read elements from user until they said stop then find sum of all numbers

# sum = 0
# ch = 'y'

# while ch == 'y' :
#     n = int(input('enter a number :'))
#     sum += n
#     ch = input('Enter your choise (y/n):')
# print(sum)

# w.a.p to read elements from user until they said stop then add only even numbers

# sum = 0 
# ch = 'y'

# while ch == 'y' :
#     n = int(input('enter a number :'))
#     if(n % 2 == 0):
#         sum += n
#     ch = input('enter your choise (y/n):')

# print(sum)





# project menu card

# print('1.Idly - 40.0\n2.Dosa - 60.0\n3.Vada -100.0\n4.Puri -80.0')
# ch = 'y'
# cost = 0
# billamt = 0
# itemname = ''
# cgst=2.5
# sgst=2.5
# cgstamt = 0
# sgstamt = 0
# finalbillamt = 0


# while (ch == 'y'):
#     itemch = int(input('Enter your item choise :'))
#     if(itemch == 1):
#         itemname = 'Idly'
#         cost = 40.0
#     elif(itemch == 2):
#         itemname = 'Dosa'
#         cost = 60.0
#     elif(itemch == 3):
#         itemname = 'Vada'
#         cost = 100.0
#     elif(itemch == 4):
#         itemname = 'Puri'
#         cost = 80.0
#     else :
#         print('Please enter valid choise')

#     print(f'{itemname} cost is : {cost}')
#     qty = int(input('Enter quantity:'))
#     billamt = cost * qty
#     print(f'Bill amount is : {billamt}')
#     ch = input('Do you want to continue(y/n):')

# print(billamt)

#  billamt = cost * qty
#     cgstamt = billamt * cgst /100
#     sgstamt = billamt * sgstamt /100
#     finalbillamt = billamt + cgstamt + sgstamt

# control statements

# passedhts = [1122,1169,1236,1237,1175,1139]
# hallticket = int(input('enter your hall ticket number:'))
# c = 0
# for i in passedhts :
#     if(hallticket == i):
#         c=c+1
#         break

# if c == 0:
#     print('failed')
# else :
#     print('Pass')    
        
# c =0
# for i in passedhts :
#     c= c+1
#     if( i == hallticket):
#         print('Pass')
#         break
# else :
#     print('fail')

# print(c)


# w.a.p to print 1 to n numbers except 7 didvisibles

n = int (input('Enter a number:'))

for i in range(1,n+1):
    if( i % 7 == 0):
        continue
    print(i,end='\t')