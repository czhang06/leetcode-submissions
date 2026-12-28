class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        
        first = {0: -1}
        running = best = 0

        for i, num in enumerate(nums):
            running += 1 if num == 1 else -1
            if running in first:
                best = max(best, i - first[running])
            else:
                first[running] = i
        return best