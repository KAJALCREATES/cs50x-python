# ask user for their name
# now rater than making separate strip and title i ca code more concise way by adding it here
name = input ("what's your name? ").strip().title()

#remove whitespace from str
#remove extra space
#we can add capitalize string in this rather than putting it in the next line
#name = name.strip().title()

#capitalize user's name
# we can use capitalize instead of title if we want only the first letter of first word to capitalize
#title capitalizes first letter of every single word
#name = name.title()

#split user's name into first and last name
first, last = name.split(" ")

#say hello to user
print ("hello,", name) # can also use ("hello, " + name)
"""
if we use format 
print("hello,")
print(name)
# it shows ans as 
# hello,
# david 
basically in the next line
"""
print("hello, ", end="") 
print(name)
print("hello,\"friend\"")
print(f"hello, {first}")