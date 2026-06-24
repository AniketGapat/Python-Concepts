# Creating a set
empty_set = set() # creates an empty set
print("Empty set:", empty_set)

fruits = {"apple", "banana", "cherry", "banana"} # duplicate 'banana' will be ignored
print("Initial set:", fruits)
print("Length of set:", len(fruits)) # length will be 3 due to duplicate 'banana' being ignored

# Adding an element
fruits.add("orange")
print("After adding 'orange':", fruits)

# Removing an element
fruits.remove("banana")
print("After removing 'banana':", fruits)

fruits.discard("grape") # discard does not raise an error if the element is not found
print("After discarding 'grape':", fruits)

fruits.pop() # removes and returns an arbitrary/random element from the set
print("After popping an element:", fruits)

# Set operations
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

print("Union:", set_a | set_b) # Union of set_a and set_b without repeating common elements
print(set_a.union(set_b)) # Another way to get the union without repeating common elements

print("Intersection:", set_a & set_b) # Intersection of set_a and set_b
print(set_a.intersection(set_b)) # Another way to get the intersection/ common elements between set_a and set_b

print("Difference:", set_a - set_b) # Difference of set_a and set_b
print("Symmetric Difference:", set_a ^ set_b) # Symmetric difference of set_a and set_b

# Checking membership
print("Is 2 in set_a?", 2 in set_a)

# Iterating over a set
for item in fruits:
    print("Fruit:", item)

print("WAP You are given a list of subjects for students. Assume one classroom is required for 1 subject. How many classrooms are needed by all students.")
subjects = { "python", "java", "C++", "python", "javascript", "java", "python", "java", "C++", "C" }
print("Unique subjects:", subjects) # duplicates will be ignored
print("Number of classrooms needed:", len(subjects))