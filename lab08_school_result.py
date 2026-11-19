print("===========================================")
print("        SCHOOL RESULT PROCESSING           ")
print("===========================================")
name = input("Enter Student Name : ")
roll = int(input("Enter Roll Number  : "))
print("                                           ")
print("--- Enter Marks for 5 subjects (0-100) ---")

total = 0
failed = False

for i in range(1,6):
    marks = float(input(f"Enter marks for subject {i}: "))

    if marks <0 and marks > 100:
        print("Invalid marks!")
        exit()

    total += marks

    if marks <40:
        failed = True

percentage = total * 100 / 500

if failed:
    result = "FAIL"
    grade = "F"
    remark = "Failed in one or more subjects"

elif percentage >= 90:
    result = "PASS"
    grade = "A+"
    remark = "Outstanding"

elif percentage >= 80:
    result = "PASS"
    grade = "A"
    remark = "Excellent"

elif percentage >= 70:
    result = "PASS"
    grade = "B"
    remark = "Very Good"

elif percentage >= 60:
    result = "PASS"
    grade = "C"
    remark = "Good"

elif percentage >= 50:
    result = "PASS"
    grade = "D"
    remark = "Satisfactory"

else:
    result = "FAIL"
    grade = "F"
    remark = "Poor"

print(" " * 50)
print("=" * 50)
print("         STUDENT REPORT CARD               ")
print("=" * 50)
print(f"  Student Name : {name}")
print(f"  Roll Number  : {roll}")
print("-" * 50)
print(f"  Total Marks  : {total} / 500.0")
print(f"  Percentage   : {percentage:.2f}%     ")
print(f"  Result       : {result}")
print(f"  Grade        : {grade}")
print(f"  Remarks      : {remark}")
print("=" * 50)



# returns:
# =====================================
#       SCHOOL RESULT PROCESSING           
# =====================================
# Enter Student Name : Aarav Sharma
# Enter Roll Number  : 1024
                                           
# --- Enter Marks for 5 subjects (0-100) ---
# Enter marks for subject 1: 85
# Enter marks for subject 2: 92
# Enter marks for subject 3: 78
# Enter marks for subject 4: 88
# Enter marks for subject 5: 90
                                           
# =====================================
#          STUDENT REPORT CARD               
# =====================================
#   Student Name : Aarav Sharma
#   Roll Number  : 1024
# -------------------------------------
#   Total Marks  : 433.0 / 500.0
#   Percentage   : 86.60%     
#   Result       : PASS
#   Grade        : A
#   Remarks      : Excellent
# =====================================