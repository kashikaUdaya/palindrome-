word = str(input("enter a word: "))
array1 = []
for i in word:
    array1.append(i)

string = ""
for i in range(len(array1)-1,-1,-1):
    string = string + str(array1[i])

if string == word:
    print("yes, the word",word,"is a palindrome")
else:
    print("no, the word",word,"is not a palindrome")
