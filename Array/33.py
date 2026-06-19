'''33.
347. Top K Frequent Elements

Given an integer array nums and an integer k, return the k most frequent elements. You may return the answer in any order.

Example 1:

Input: nums = [1,1,1,2,2,3], k = 2

Output: [1,2]

Example 2:

Input: nums = [1], k = 1

Output: [1]

Example 3:

Input: nums = [1,2,1,2,1,2,3,1,3,2], k = 2

Output: [1,2]'''

nums = [10,10,10,20,20,30,30,30,30]
k = 2
more=[]
prev=[]
for i in range(len(nums)):
     count=0
     for j in range(len(nums)):
       if nums[i] not in prev:
         if nums[i]==nums[j]:
             count+=1
             prev.append(nums[i])
     if count>1:
           more.append(nums[i])
print(prev[:k])
