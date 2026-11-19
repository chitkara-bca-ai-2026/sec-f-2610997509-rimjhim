import math
print("========================================")
print("      ENGINEERING CALCULATION TOOL      ")
print("========================================")
value = float(input("Enter a numerical value: "))
exponent = float(input("Enter an exponent: "))
decimal = float(input("Enter a decimal measurement: "))
power = math.pow(value,exponent)
square_root = math.sqrt(value)
ceil = math.ceil(decimal)
floor = math.floor(decimal)
print("                                        ")
print("--- Results ---")
print(f"  Value              : {value}")
print(f"  Exponent           : {exponent}")
print(f"  Power(pow)         : {power}")
print(f"  Square Root (sqrt) : {square_root:.4f}")
print(f"  Decimal Value      : {decimal}")
print(f"  Ceil Value         : {ceil}")
print(f"  Floor Value        : {floor}")
print("========================================")



# returns:
# ========================================
#       ENGINEERING CALCULATION TOOL      
# ========================================
# Enter a numerical value: 16
# Enter an exponent: 2
# Enter a decimal measurement: 4.7
                                        
# --- Results ---
#   Value              : 16.0
#   Exponent           : 2.0
#   Power(pow)         : 256.0
#   Square Root (sqrt) : 4.0000
#   Decimal Value      : 4.7
#   Ceil Value         : 5
#   Floor Value        : 4
# ========================================