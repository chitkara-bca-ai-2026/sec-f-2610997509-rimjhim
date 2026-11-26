print("==========================================")
print("      CLOTHING STORE BILLING SYSTEM       ")
print("==========================================")
name = input("Enter Customer Name: ")
garment = input("Enter Garment Name: ")
price_per_garment = float(input("Enter Price of one garment: "))
quantity = int(input("Enter Number of Garments: "))
total_amount = quantity * price_per_garment
print(" ")
print("==========================================")
print("               BILL                       ")
print("==========================================")
print(f"  Customer Name  : {name}")
print(f"  Garment Name   : {garment}")
print(f"  Price per Unit : Rs. {price_per_garment}")
print(f"  Quantity       : {quantity}")
print(f"  Total Amount   : Rs. {total_amount}")
print("==========================================")



# returns:
# ==========================================
#       CLOTHING STORE BILLING SYSTEM       
# ==========================================
# Enter Customer Name: Ravi Kumar
# Enter Garment Name: Shirt
# Enter Price of one garment: 500
# Enter Number of Garments: 3
 
# ==========================================
#                BILL                       
# ==========================================
#   Customer Name  : Ravi Kumar
#   Garment Name   : Shirt
#   Price per Unit : Rs. 500.0
#   Quantity       : 3
#   Total Amount   : Rs. 1500.0
# ==========================================