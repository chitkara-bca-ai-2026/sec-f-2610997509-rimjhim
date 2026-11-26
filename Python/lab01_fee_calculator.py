tuition = float(input("Enter tuition fee: "))
lab = float(input("Enter lab fee: "))
library = float(input("Enter library fee: "))
exam = float(input("Enter exam fee: "))
discount = float(input("Enter discount amount: "))
total_fee_before_dis = tuition + lab + library + exam
total_fee_after_dis = total_fee_before_dis - discount
per_sem_fee = total_fee_after_dis * 1
per_year_fee = total_fee_after_dis * 2
monthly_installment = per_year_fee / 12



print(f"Tuition Fee: {tuition}")
print(f"Lab Fee: {lab}")
print(f"Library Fee: {library}")
print(f"Exam Fee: {exam}")
print(f"Total Fee: {total_fee_before_dis}")
print(f"Discount: {discount}")
print(f"Fee after Discount: {total_fee_after_dis}")
print(f"Annual Fee: {per_year_fee}")
print(f"Monthly Installment: {monthly_installment:.2f}")

# returns
# Tuition Fee: 25000.0
# Lab Fee: 5000.0
# Library Fee: 2000.0
# Exam Fee: 3000.0
# Total Fee: 35000.0
# Discount: 2500.0
# Fee after Discount: 32500.0
# Annual Fee: 65000.0
# Monthly Installment: 5416.67