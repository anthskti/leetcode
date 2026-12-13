class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # return the number of subarrays (contiguous + non-empty) of k

        # brute force O(n^2)

        # utilizing prefix and hashmap, we can generate a a map of all sums in O(n) time

        count = 0
        current_sum = 0
        prefix_count = {0: 1} # 0 is the goal, 1 is the number of times it appears
        # for edge case

        for num in nums:
            current_sum += num

            if (current_sum - k) in prefix_count:
                count += prefix_count[current_sum - k]

            # record current prefix
            prefix_count[current_sum] = prefix_count.get(current_sum, 0) + 1

        return count

    # Time O(n)
    # Space O(1)
        