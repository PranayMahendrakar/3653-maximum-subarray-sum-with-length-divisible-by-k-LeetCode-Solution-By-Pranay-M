class Solution:
    def maxSubarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]
        
        # For each position i, we want to find j < i such that (i - j) % k == 0
        # This means i % k == j % k
        # We want to maximize prefix[i] - prefix[j], so minimize prefix[j]
        
        min_prefix = {0: 0}  # min_prefix[r] = minimum prefix sum for index with mod k = r
        max_sum = float('-inf')
        
        for i in range(1, n + 1):
            r = i % k
            if r in min_prefix:
                max_sum = max(max_sum, prefix[i] - min_prefix[r])
            if r not in min_prefix:
                min_prefix[r] = prefix[i]
            else:
                min_prefix[r] = min(min_prefix[r], prefix[i])
        
        return max_sum