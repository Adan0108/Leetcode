# # House Robber (1-DP)
#
# **MediumTopics**
#
# You are given an integer array `nums`
# where `nums[i]` represents the amount of money
# in the `i`th house.
#
# The houses are arranged in a straight line.
#
# This means the `i`th house is adjacent to:
#
# - house `i - 1`
# - house `i + 1`
#
# You want to rob money from the houses,
# but you cannot rob **two adjacent houses**.
#
# If two adjacent houses are robbed,
# the security system will alert the police.
#
# Return the **maximum** amount of money
# you can rob without alerting the police.
#
# **Example 1:**
#
# ```java
# Input: nums = [1,1,3,3]
#
# Output: 4
# ```
#
# Explanation:
#
# Rob house `0` and house `2`:
#
# `nums[0] + nums[2]`
# `= 1 + 3`
# `= 4`
#
# **Example 2:**
#
# ```java
# Input: nums = [2,9,8,3,6]
#
# Output: 16
# ```
#
# Explanation:
#
# Rob house `0`, house `2`, and house `4`:
#
# `nums[0] + nums[2] + nums[4]`
# `= 2 + 8 + 6`
# `= 16`
#
# **Constraints:**
#
# - `1 <= nums.length <= 100`
# - `0 <= nums[i] <= 100`

class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1, rob2 = 0, 0

        # rob1 = best amount up to house i - 2
        # rob2 = best amount up to house i - 1
        #
        # For every current house n, we have 2 choices:
        #
        # 1. Rob current house:
        #    We cannot rob the previous house,
        #    so we add current money n
        #    to rob1 (best result from i - 2).
        #
        #    current choice = n + rob1
        #
        # 2. Skip current house:
        #    Then we just keep rob2,
        #    because rob2 is already the best result
        #    up to the previous house.
        #
        # Take the better choice.

        for n in nums:
            temp = max(n + rob1, rob2)

            # Shift DP values forward:
            #
            # old rob2 becomes the new rob1
            # because it is now the result for i - 2
            rob1 = rob2

            # temp is the best result up to current house,
            # so it becomes the new rob2
            rob2 = temp

        # After processing all houses,
        # rob2 stores the best result up to the last house.
        #
        # So rob2 is the maximum amount we can rob overall.
        return rob2