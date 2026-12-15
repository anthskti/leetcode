class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # return bool weather the jump to the last element works.
        # greedy
        # start at nums[0], move forward until you hit that element. 
        # if we reach len(nums) return true

        max_reach = 0

        for i in range(len(nums)):
            if not (i <= max_reach):
                return False

            max_reach = max(i+nums[i], max_reach)
            if max_reach >= len(nums) -1:
                return True

        return False

    # Time O(n)
    # Space O(1)
            
            



        
        