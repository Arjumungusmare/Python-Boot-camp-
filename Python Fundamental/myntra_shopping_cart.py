# 1. Myntra Shopping Discount Cart
price1 = input("Enter the price of Item 1: ")
price2 = input("Enter the price of Item 2: ")

new_price1 = int(price1)
new_price2 = int(price2)
subtotal = new_price1 + new_price2
discount_price = 15
discount = (subtotal * discount_price) / 100
Delivery_fee = 99
print((subtotal - discount) + Delivery_fee)

# 2. Café Outing Split-Bill Calculator
cafe_bill = input("How much cafe Bill is: ")
member = input("how many people are sharing the bill: ")
discount = 10

new_cafe_bill = int(cafe_bill)
new_member = int(member)
tip = (new_cafe_bill * discount) / 100
total = new_cafe_bill + tip

each_person = total // new_member
print(each_person)

# Instagram Reel Engagement Tracker
views = input("how many views the Reel received: ")
likes = input("how many likes the Reel received: ")
comments = input("how many comments the Reel received: ")

new_comments = int(comments)
new_likes = int(likes)
new_views = int(views)

percentage = ((new_likes + new_comments) / new_views) * 100
print("Total Views:", new_views)
print("Total Likes:", new_likes)
print("Total Comments:", new_comments)
print("Engagement Rate:", percentage, "%")

# 4. Monthly Allowance & Savings Planner
pocket_money = input("How much money did you receive: ")
canteen = input("How much money did you spend on canteen: ")
transport = input("How much money did you spend on transport: ")
shopping = input("How much money did you spend on shopping: ")

new_pocket_money = float(pocket_money)
new_canteen = float(canteen)
new_transport = float(transport)
new_shopping = float(shopping)

total = new_canteen + new_transport + new_shopping
remaining_savings = new_pocket_money - total 
is_budget_safe = total <= new_pocket_money

print("\n===== Monthly Budget Summary =====")
print("Monthly Pocket Money:", new_pocket_money)
print("Canteen Expenses:", new_canteen)
print("Transport Expenses:", new_transport)
print("Shopping Expenses:", new_shopping)
print("Total Expenses:", total)
print("Remaining Savings:", remaining_savings)
print("Is Budget Safe:", is_budget_safe)
