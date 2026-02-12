prices=[100,200,300]
discount = 10 #10% discount
final_prices =[]
for price in prices :
    final_price = price -(price*discount/100)
    final_prices.append(final_price)
print(final_prices)
#So here we find discount of aray by using for loops but what if we have much array so we will use boardcasting 
#it is in solution