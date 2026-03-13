str1 = 'Hello World!'
str2 = "This is Python's programming"

# Escpape Sequence characters in Python:
# \n -> new line
# \t -> tab
# \' -> single quote
# \" -> double quote

print(str1)
print(str2)
print(str1 + " " +str2) # Concatenation of two strings using + operator
print(f'{str1} \t {str2}')

print("------------ Indexing of Strings ------------")
name = "aniket"
ch = name[0] # Accessing the first character of the string
print(ch)
print(name[1]) # Accessing the second character of the string

print("------------ Slicing of Strings ------------")
print(name[0:3]) # Slicing the string from index 0 to 2 (3-1)
print(name[:4]) # Slicing the string from index 0 to 3 (4-1)
print(name[2:]) # Slicing the string from index 2 to the end of the string
print(name[:]) # Slicing the string from index 0 to the end of the string
print(name[-1]) # Accessing the last character of the string
print(name[-3:]) # Slicing the string from index -3 to the end of the string
print(name[:-2]) # Slicing the string from index 0 to -3 (length of the string - 2)

print("------------ String Functions ------------")
text = "welcome to python programming  "
text = text.capitalize() # Capitalizes the first character of the string
print(text)

print(len(text)) # Returns the length of the string

print(text.upper())  # Converts all characters of the string to uppercase

print(text.lower()) # Converts all characters of the string to lowercase

print(text.title()) # Converts the first character of each word to uppercase

print(text.strip()) # Removes leading and trailing whitespace from the string

print(text.replace("o", "a")) # Replaces all occurrences of "o" with "a" in the string

print(text.find("o")) # Returns the index of the first occurrence of "o" in the string, returns -1 if not found

print(text.count("p")) # Returns the number of occurrences of "p" in the string

print(text.startswith("W")) # Returns True if the string starts with "H", otherwise returns False

print(text.endswith("!")) # Returns True if the string ends with "!", otherwise returns False

print(text.isalpha()) # Returns True if all characters in the string are alphabetic, otherwise returns False

print(text.isdigit()) # Returns True if all characters in the string are digits, otherwise returns False

print(text.isalnum()) # Returns True if all characters in the string are alphanumeric, otherwise returns False

text = text.split() # Splits the string into a list of words
print(text)

