class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # return largest sum from a subarray of nums
        # non empty and continuous

        # sliding window approach
        # greedy style

        # edge case: if len(nums) == 1, return it
        
        # we should start a new subarray everytime our current sum is less than 

        max_sum = nums[0]
        current_sum = 0

        for num in nums:
            if current_sum > 0 and current_sum + num > 0:
                current_sum += num

            else:
                current_sum = num
            
            max_sum = max(max_sum, current_sum)

        return max_sum

        # Time O(n)
        # Space O(1)
