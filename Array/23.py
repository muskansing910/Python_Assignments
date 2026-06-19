'''23.Given an array of integers nums and an integer k, return the total number of subarrays whose sum equals to k.
A subarray is a contiguous non-empty sequence of elements within an array.
Example 1:

Input: nums = [1,1,1], k = 2
Output: 2
Example 2:

Input: nums = [1,2,3], k = 3
Output: 2
 '''
nums = [1,2,3]
k = 3
ans=0
for i in range(len(nums)):
    for j in range(i,len(nums)):
         s=sum(nums[i:j+1])
         print(s)
         if s==k:
            ans+=1
print(ans)