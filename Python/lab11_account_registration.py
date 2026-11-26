username = input("Enter your username: ")
password = input("Enter your password: ")
print("=======================================")
print("PASSWORD VALIDATION REPORT             ")
print("=======================================")
length = len(password)
masked_pass = "*" * length
print(f"Username: {username}")
print(f"Password: {masked_pass}")
print("                                       ")

print("---- Validation Rules ----")

has_digit = any(ch.isdigit() for ch in password)
has_upper = any(ch.isupper() for ch in password)

if length >= 8:
    print(f"[PASS] Minimum 8 character ({length} characters)")
else:
    print(f"[FAIL] Minimum 8 character ({length} characters)")

if has_digit:
    print(f"[PASS] At least one digit")
else:
    print(f"[FAIL] At least one digit")

if has_upper:
    print(f"[PASS] At least one uppercase letter")
else:
    print(f"[FAIL] At least one uppercase letter")

#final validation
if length >= 8 and has_digit and has_upper:
    result = "Password is VALID!"
    status = f"Account created successfully for {username}!"
else:
    result = "Password is INVALID!"
    status = "Account cannot be created!"

print("----Result----")
print(f"{result}")
print(f"{status}")
print("                                         ")
print("=======================================")


# returns:
# Enter your username: student_user
# Enter your password: Secure@123
# =======================================
# PASSWORD VALIDATION REPORT             
# =======================================
# Username: student_user
# Password: **********
                                       
# ---- Validation Rules ----
# [PASS] Minimum 8 character (10 characters)
# [PASS] At least one digit
# [PASS] At least one uppercase letter
# ----Result----
# Password is VALID!
# Account created successfully for student_user!
                                         
# =======================================




