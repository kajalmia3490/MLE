# Take price of 3 products as input
monitor = float(input("Enter price of monitor: "))
keyboard = float(input("Enter price of keyboard: "))
mouse = float(input("Enter price of mouse: "))

# total bill
total_bill = monitor + keyboard + mouse
print("Total Bill is:", total_bill)

# average price of product
avg_price = total_bill / 3
print("AVG is:", avg_price)

# super hero name check starts with 's' or 'S'
superhero_name = input("Enter your super hero name: ")
print(superhero_name.startswith(("s", "S")))

