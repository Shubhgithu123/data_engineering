pizzacost = float(input("Enter pizza cost : "))
qty = int(input('Enter Quantity :'))
billAmt = pizzacost * qty;
dicount = 10 ;
discountAmt = pizzacost * (dicount/100);
finalprice = pizzacost - discountAmt;

print(f'PIZZA COST : {pizzacost}')
print(f'BILL AMOUNT : {billAmt} , QUANTITY : {qty}')
print(f'DISCOUNT {dicount} : {discountAmt}')
print(f'FINAL PRICE : {finalprice}')




