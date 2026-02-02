price = float(input("Enter item price: ")) 
quantity = int(input("Enter quantity: ")) 
subtotal = price * quantity 
tax = subtotal * 0.05   # 5% tax 
total_bill = subtotal + tax 
print("Subtotal = Rs.", subtotal) 
print("Tax = Rs.", tax) 
print("Total Bill Amount = Rs.", total_bill)
