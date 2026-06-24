info = {
    "name" : "Aniket",
    "age" : 22,
    "city" : "Pune"
}
print(info)
print(info["name"])
print(info["age"])
print(info["city"])

info["language"] = "Python"
print(info)

info["age"] = 29
print(info)

print("------------ Nested Dictionary -------------")
student = {
    "name" : "Aniket",
    "age" : 29,
    "subjects" : {
        "maths" : 90,
        "science" : 85,
        "english" : 95
    },
    "language" : ["Java", "Python"]
}

print(student)
print(student["name"])
print(student["subjects"])
print(student["subjects"]["maths"])
print(student["language"])
print(student["language"][1])

print("------------ Dictionary Methods -------------")
print(student.keys()) # returns a view object that displays a list of all the keys in the dictionary.
print(list(student.keys())) # returns a list of all the keys in the dictionary.
print(len(list(student.keys()))) # returns the number of keys in the dictionary.

print(student.values()) # returns a view object that displays a list of all the values in the dictionary.
print(list(student.values())) # returns a list of all the values in the dictionary.
print(len(list(student.values()))) # returns a list of all the values in the dictionary.

print(student.items()) # returns a view object that displays a list of dictionary's key-value tuple pairs.
pairs = list(student.items()) # returns a list of dictionary's key-value tuple pairs.
print(pairs[1]) # returns the second key-value pair in the list of pairs.

print(student.get("name")) # returns the value of the specified key.
print(student.get("subjects").get("maths")) # returns the value of the nested key 'maths' under 'subjects', or None if any key does not exist.
print(student.get("language")[1]) # returns the value of the nested key 'language' at index 1, or None if 'language' does not exist in the dictionary.

print(student.get("hobbies")) # returns None if the key 'hobbies' does not exist in the dictionary.
print(student.get("hobbies", "Not Found")) # returns 'Not Found' if the key 'hobbies' does not exist in the dictionary.

student.pop("age") # removes the key 'age' and returns its value.
print(student)

student.update({"hobbies": "cricket"}) # updates the dictionary with the key-value pair from the provided dictionary. If the key already exists, its value is updated; otherwise, a new key-value pair is added.
print(student)

student.popitem() # removes and returns the last key-value pair inserted into the dictionary.
print(student)

student.update({"hobbies": "football", "name" : "G Aniket"}) # updates the value of the existing key 'hobbies' to 'football' if it exists, and adds a new key-value pair 'age': 30 if 'age' does not exist in the dictionary.
print(student)

student.clear() # removes all the key-value pairs from the dictionary, leaving it empty.
print(student)