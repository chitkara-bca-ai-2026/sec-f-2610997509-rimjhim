print("=============================================")
print("        CALENDAR VERIFICATION SYSTEM         ")
print("=============================================")
year = int(input("Enter year: "))
print("                                             ")
print("---------------------------------------------")

if year > 0:
    if year % 100 == 0 and year % 400 == 0:
        status = "LEAP YEAR"
        days_in_year = "366 days"
        days_in_february = "29 days"
        reason = "Century year and also divisible by 400"
    elif year % 4 == 0 and year % 100 != 0:
        status = "LEAP YEAR"
        days_in_year = "366 days"
        days_in_february = "29 days"
        reason = "Divisible by 4 and not a century year"
    else:
        status = "COMMON YEAR"
        days_in_year = "365 days"
        days_in_february = "28 days"
        reason = "Not divisible by 4"
else:
    print("error")


print(f"Year: {year}")
print(f"Status: {status}")
print(f"Days in Year: {days_in_year}")
print(f"Days in February: {days_in_february}")
print(f"Reason: {reason}")
print(f"---------------------------------------------")




# returns:
# =============================================
#         CALENDAR VERIFICATION SYSTEM         
# =============================================
# Enter year: 2024
                                             
# ---------------------------------------------
# Year: 2024
# Status: LEAP YEAR
# Days in Year: 366 days
# Days in February: 29 days
# Reason: Divisible by 4 and not a century year
# ---------------------------------------------
