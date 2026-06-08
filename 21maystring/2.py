'''
2.
Find the Most Frequently Occurring Word
News Channel Keyword Analyzer

A news agency analyzes breaking news headlines to identify the most repeated keyword in a report.

Write a Python program to find the word with the highest frequency.

Input:
india won the match and india created history
Output:
india'''
s=input("enter the striing ")
words=s.split()
count=1
prev=""
rep=""
for i in range(len(words)):
    if words[i] in prev:
       count+=1
       if rep!=words[i]:
          
          rep+=words[i]
      
    else:
        prev+=words[i]
#print(count)
print(rep)