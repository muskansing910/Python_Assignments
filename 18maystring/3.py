'''
3.
Word Counter in Complaint Message

A customer care system wants to count how many words are present in a complaint message.

Input:
Enter complaint: Delivery was delayed again today

Output:
Total words: 5
'''

word=input("Enter complaint:")
count=1
for i in range(len(word)):
    if word[i-1]==" ":
        count+=1
print("Total words:",count)