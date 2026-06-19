'''3. 3.5 marks

Secure Password Analysis

A cybersecurity team wants to identify pairs of passwords having no common characters.

Problem Statement:

Given N strings, count the number of pairs that do not share any common character.

Example:

Input

N = 4
passwords[] = {"abc", "de", "fg", "ad"}

Output

3

Explanation

("abc","de") 
("abc","fg")
("de","fg")

'''
password=[]
n=int(input("enter the length of string"))
for i in range(n):
    password.append(input())
print(password)

s=str(password)
print(s)
words=s.split()
count=0
for i in range(words):
     for j in range(i,words[i]):
           if words[i][j] is not in words[i]:
                   count+=1
print(count)
               


