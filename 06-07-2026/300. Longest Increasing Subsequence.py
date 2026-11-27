def LIS(nums):
    n = len(nums)
    dp = [1]*n
    for i in range(n):
        for j in range(i):
            if nums[i]>nums[j]:
                dp[i] = max(dp[i],dp[j]+1)
    return max(dp)
nums = [10,9,2,5,3,7,101,18]

## optimal code
# The optimal code to find the Longest Increasing Subsequence (LIS) length uses dynamic programming with binary search (patience sorting),
# running in O(n log n) time and O(n) space
# import bisect
# def length_of_lis(nums: list[int]) -> int:
#   tails = []
#   for x in nums:
#     idx = bisect.bisect_left(tails, x)
#     if idx == len(tails):
#       tails.append(x)
#     else:
#       tails[idx] = x
#   return len(tails)
