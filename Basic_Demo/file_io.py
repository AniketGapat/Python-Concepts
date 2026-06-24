f = open("demo.txt", "r")
data = f.read()
print(data)
print(type(data))

# lines = f.readlines() #reads all the lines and returns a list of lines
# print(lines)

# line1 = f.readline() #reads one line at a time
# print(line1)

# str = f.read(10) # reads 10 characters from the file
# print(str)

f.close()

f = open("demo.txt", "w") # opens the file in write mode, if the file already exists it will overwrite the content
f.write("I am proficient in Java Language")
f.close()

f = open("demo.txt", "a") # opens the file in append mode, it will add content to the end of the file
f.write("\nI am proficient in Python Language")
f.close()

with open("demo.txt", "a+") as f:
    print(f.read()) #This line will not print anything because the file pointer is at the end of the file after opening in append mode
    f.write("\nI am proficient in Automation Testing") # This line will add content to the end of the file
    print(f.read()) #This line will not print anything because the file pointer is still at the end of the file after writing

# import os
# os.remove("sample.txt") # This line will delete the file named "sample.txt" from the current directory

print("File I/O practice program quesstions")

with open("practice.txt", "w") as f:
    f.write("Hi everyone\nwe are larning file I/O\n")
    f.write("using java. \nI like programming in java.")

with open("practice.txt", "r") as f:
    data = f.read()
    new_data = data.replace("java", "Python") # This line will replace all occurrences of "java" with "Python" in the data read from the file
    print(new_data) # This line will print the modified data with "Python" instead of "java"

with open("practice.txt", "w") as f:
    f.write(new_data) # This line will write the modified data back to the file, overwriting the original content

# with open("practice.txt", "r") as f:
#     word = "learning"
#     data = f.read()
#     if(data.find(word) != -1): # This line will check if the word "learning" is present in the data read from the file
#         print("Yes, the word 'learning' is present in the file.")
#     else:
#         print("No, the word 'learning' is not present in the file.")

def check_for_word(file_name, word):
    with open(file_name, "r") as f:
        data = f.read()
        if(data.find(word) != -1):
            print(f"Yes, the word '{word}' is present in the file.")
        else:
            print(f"No, the word '{word}' is not present in the file.")

check_for_word("practice.txt", "Python")

def check_for_line(file_name, word):
    data = True
    line_no = 1
    with open(file_name, "r") as f:
        while data:
            data = f.readline()
            if(word in data):
                print(f"word '{word}' found at line {line_no}")
            line_no += 1
        return -1
check_for_line("practice.txt", "Python")

with open("loans.csv", "r") as f:
    data = f.read()
    print(data)

    count = 0
    nums = data.split(",")
    for val in nums:
        if(int(val) % 2 == 0):
            print(int(val))
            count += 1
    print(f"Total even numbers in the file: {count}")
    