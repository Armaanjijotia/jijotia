str1=input("enter the statement : ")

count=int(str1.count(input("enter the word : ")))
print(count,"Count of the is: ")
s = str1
rev = " "
for ch in s:
    rev = ch + rev
print(rev)

