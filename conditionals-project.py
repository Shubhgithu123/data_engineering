annual_salary = int(input('Enter your annual salary:'))

monthly_salary = annual_salary / 12

if(monthly_salary >= 25000):
    cbil_score = int(input('Enter your cbil score :'))

    if( cbil_score >= 750 ):
        print('1.Home loan - 11.4\n2.Car loan - 15.6\n3.Marriage Loan - 22.8\n4.Personal Loan - 28.9')

        ch = int(input("Enter your choise : "))
        loan_type = ''
        loan_interest = 0.0

        if(ch == 1) : 
            loan_type = 'Home loan'
            loan_interest = 11.4
        elif(ch == 2) : 
            loan_type = 'Car loan'
            loan_interest = 15.6
        elif(ch == 3) : 
            loan_type = 'Marriage loan'
            loan_interest = 22.8
        elif(ch == 4) : 
            loan_type = 'Personal loan'
            loan_interest = 28.9
        else:
            print('invalid loan choise')

        print(loan_interest)

        amount = int(input("Enter your loan amount :"))

        duration_year = int(input("enter duration : "))

        Interest_amount = amount * duration_year * loan_interest /100

        r = loan_interest / 12 *100 

        n = duration_year * 12 

        compounding_factor = (1+r)**n

        emi = amount * ((r*compounding_factor)/(compounding_factor-1))

        final_loan_amount = emi - n

        print(f'Loan Type : {loan_type},Interest amount : {Interest_amount} , EMI amount : {emi} , Final Loan Amount : {final_loan_amount} , Interest : {loan_interest} , Total interest : {final_loan_amount - amount},Duration : {duration_year}')
        
    else:
        print('Due to less cbil score your application rejected')

else:
    print('Due to less sal your application rejected')
