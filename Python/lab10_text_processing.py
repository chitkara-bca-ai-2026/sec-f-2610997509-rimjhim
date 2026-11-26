print("=======================================")
print("          TEXT PROCESSING TOOL         ")
print("=======================================")
sentence = input("Enter a sentence: ")
print("                                       ")
print("----Processing Results----             ")
ch = int(input("Enter position for indexing: "))
ch1 = sentence[ch]
print(f"Character at position {ch} : '{ch1}' ")
start_index = int(input("Enter start index for slicing : "))
end_index = int(input("Enter end index for slicing   : "))
str = sentence[start_index:end_index]
print(f"Sliced String [{start_index}:{end_index}]       : '{str}' ")
upper = sentence.upper()
lower = sentence.lower()
print(f"Uppercase                     : {upper}")
print(f"Lowercase                     : {lower}")
replace1 = input("Enter word to replace         : ")
replacement = input("Enter replacement word        : ")
replaced = sentence.replace(replace1,replacement)
print(f"After replace                 : {replaced}")
length = len(sentence)
print(f"Length of sentence            : {length}")
print("                                     ")
print("========================================")
print("Analysis Complete!")
print("========================================")



# returns:
# =======================================
#           TEXT PROCESSING TOOL         
# =======================================
# Enter a sentence: Hello World
                                       
# ----Processing Results----             
# Enter position for indexing: 4 
# Character at position 4 : 'o' 
# Enter start index for slicing : 0
# Enter end index for slicing   : 5
# Sliced String [0:5]       : 'Hello' 
# Uppercase                     : HELLO WORLD
# Lowercase                     : hello world
# Enter word to replace         : Hello
# Enter replacement word        : Hi
# After replace                 : Hi World
# Length of sentence            : 11
                                     
# ========================================
# Analysis Complete!
# ========================================