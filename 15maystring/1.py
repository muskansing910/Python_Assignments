'''1.Vowel Counter in Customer Feedback

 A company wants to analyze customer feedback messages by counting how many vowels are present in the feedback.

Input: Enter feedback message: Hello Customer Service

Output: Total vowels: 8
'''
n=input("write your feedback ").lower()
count=0
for v in n:
     if v=='a'or v=='e' or v=='i' or v=='o' or v=='u':
           count+=1
print("total vowels = ",count)