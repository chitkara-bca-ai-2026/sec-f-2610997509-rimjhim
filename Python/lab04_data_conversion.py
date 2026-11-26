print("====================================================")
print("              DATA CONVERSION UTILITY               ")
print("====================================================")
product_name = input("Enter Product Name: ")
pdt = str(product_name)
price = input("Enter Price       : ")
prc = float(price)
quantity = input("Enter Quantity    : ")
qty = int(quantity)
total_price = prc * qty
amount_str = str(total_price)
type1 = type(product_name)
type2 = type(prc)
type3 = type(qty)
type4 = type(total_price)
type5 = type(amount_str)
print("                                                    ")
print("----------------------------------------------------")
print("                TYPE CASTING SUMMARY                ")
print("----------------------------------------------------")
print("Variable           Value         Python Type      ")
print("----------------------------------------------------")
print(f"product_name      {product_name}         {type1}   ")
print(f"price             {prc:.1f}        {type2}         ")
print(f"quantity          {qty}              {type3}       ")
print(f"total_price       {total_price}        {type4}     ")
print(f"amount_str        {total_price}        {type5}     ")
print("----------------------------------------------------")
print("                                                    ")
print("----------------------------------------------------")
print("                   TAX INVOICE                      ")
print("----------------------------------------------------")
print(f"  Product Name   : {product_name}                  ")
print(f"  Price per Unit : Rs. {prc:.2f}                 ")
print(f"  Quantity       : {qty}                      ")
print("  -------------------------------------------")
print(f"  Invoice Total  : Rs. {total_price}               ")
print("====================================================")




# returns:
# ====================================================
#               DATA CONVERSION UTILITY               
# ====================================================
# Enter Product Name: Laptop
# Enter Price       : 45000.50
# Enter Quantity    : 2
                                                    
# ----------------------------------------------------
#                 TYPE CASTING SUMMARY                
# ----------------------------------------------------
# Variable           Value         Python Type      
# ----------------------------------------------------
# product_name      Laptop         <class 'str'>   
# price             45000.5        <class 'float'>         
# quantity          2              <class 'int'>       
# total_price       90001.0        <class 'float'>     
# amount_str        90001.0        <class 'str'>     
# ----------------------------------------------------
                                                    
# ----------------------------------------------------
#                    TAX INVOICE                      
# ----------------------------------------------------
#   Product Name   : Laptop                  
#   Price per Unit : Rs. 45000.50                 
#   Quantity       : 2                      
#   -------------------------------------------
#   Invoice Total  : Rs. 90001.0               
# ====================================================