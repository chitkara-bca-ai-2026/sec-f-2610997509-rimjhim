n = int(input("Enter the number of rows: "))
print("Pattern 1: STAR TRIANGLE")
print("------------------------------------")

for i in range(1,n+1):
    for j in range(i):
        print("*",end="")
    print()
print("                                    ")


print("Pattern 2: NUMBER TRIANGLE I")
print("------------------------------------")

for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end="")
    print()
print("                                    ")


print("Pattern 3: INVERTED STAR TRIANGLE")
print("------------------------------------")

for i in range(n,0,-1):
    for j in range(i):
        print("*",end="")
    print()
print("                                    ")


print("Pattern 4: NUMBER TRIANGLE II")
print("------------------------------------")

for i in range(1,n+1):
    for j in range(1,i+1):
        print(i,end="")
    print()
print("                                    ")


print("Pattern 5: PYRAMID")
print("------------------------------------")

for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")

    for j in range(2*i-1):
        print("*",end=" ")

    print()
print("                                    ")


print("Pattern 6: DIAMOND")
print("------------------------------------")

for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")

    for j in range(2*i-1):
        print("*",end=" ")

    print()

for i in range(n-1,0,-1):
    for j in range(n-i):
        print(" ",end=" ")

    for j in range(2*i-1):
        print("*",end=" ")

    print()


# returns
# Enter the number of rows: 5
# Pattern 1: STAR TRIANGLE
# ------------------------------------
# *
# **
# ***
# ****
# *****
                                    
# Pattern 2: NUMBER TRIANGLE I
# ------------------------------------
# 1
# 12
# 123
# 1234
# 12345
                                    
# Pattern 3: INVERTED STAR TRIANGLE
# ------------------------------------
# *****
# ****
# ***
# **
# *
                                    
# Pattern 4: NUMBER TRIANGLE II
# ------------------------------------
# 1
# 22
# 333
# 4444
# 55555
                                    
# Pattern 5: PYRAMID
# ------------------------------------
#         * 
#       * * * 
#     * * * * * 
#   * * * * * * * 
# * * * * * * * * * 
                                    
# Pattern 6: DIAMOND
# ------------------------------------
#         * 
#       * * * 
#     * * * * * 
#   * * * * * * * 
# * * * * * * * * * 
#   * * * * * * * 
#     * * * * * 
#       * * * 
#         * 
