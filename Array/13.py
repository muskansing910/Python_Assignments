'''13.Given an array nums of n integers where nums[i] is in the range [1, n], return an array of all the integers in the range [1, n] that do not appear in nums.

Example 1:

Input: nums = [4,3,2,7,8,2,3,1]
Output: [5,6]
Example 2:

Input: nums = [1,1]
Output: [2]
 
'''
nums = [4,3,2,7,8,2,3,1]
nums=set(nums)
print(nums)
rem=[]
for i in range(1,len(newnums)+1):
    if i not in nums:
          rem.append(i)
print(rem)