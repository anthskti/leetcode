import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # return a list of the max subarray values at every entry

        # O(n * k)
        # for every i in k to n, check every i-k - i array and get the max
        # append it to a list, manage edge cases

        # O(nlogn)
        # originally i thought we can use a hashset, but there are not unique elemenets
        # then i thought about a hashmap, but comparison still kept the same being the size of the brute force method
        # however, a max heap heapify can work with the logn func

        # we can iterate through each value, and heappush. however how r we gonna deal with expired values? we could manage the heap to max k elements, however how would we know when to pop.
        # we could just keep adding elements until we verify its within the window. enumerate
        heap = []
        res = []

        for i, num in enumerate(nums):
            heapq.heappush(heap, (-num, i))
            if i >= k - 1:
                while heap[0][1] <= i - k:
                    heapq.heappop(heap)
                
                res.append(-heap[0][0])

        return res

        # Time O(nlogn); n for iteration, logn for heappush + heappop 
        # Space O(n)
