word = input("Enter a word: ")
letter = input("Enter a letter from the word you have chosen: ")
count = 0
i = 0
while i<len(word):
    if word[i]==letter:
        count = count+1
    i = i+1
print("The letter",letter,"in the word",word,"comes up",count,"times!")