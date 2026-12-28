class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        my_dict = defaultdict(int)
        my_dict[0] = 1
        running = out = 0
        for num in nums:
            running += num
            out += my_dict[running - k]
            my_dict[running] += 1
        return out
