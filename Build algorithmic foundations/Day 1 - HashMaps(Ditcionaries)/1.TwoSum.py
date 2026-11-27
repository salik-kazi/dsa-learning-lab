


# Problem 1 Two Sum
# You are given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

# You may assume that each input would have exactly one solution, and you may not use the same element twice.
# You can return the answer in any order.

# Example 1:

# Input: nums = [2,7,11,15], target = 9
# Output: [0,1]


# Ideology.... : 
# Complement = target - num
# New Function learned Enumerate() : Used to itrate through a itrable and returns the index and value of element in iterable.
# a = ["Python", "Java", "C++"]
# for i, v in enumerate(a):
#     print(i, v)

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        HashMap = {} 

        for i, num in enumerate(nums):
            complement = target - num
            if complement in HashMap:
                return [HashMap[complement], i]
            
            HashMap[num] = i
