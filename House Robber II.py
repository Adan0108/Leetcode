# # House Robber II (1D - DP) (Circular Houses)
#
# **MediumTopics**
#
# You are given an integer array `nums`
# where `nums[i]` represents the amount of money
# in the `i`th house.
#
# The houses are arranged in a circle.
#
# This means:
#
# - The first house and the last house are neighbors.
# - Every other house is adjacent to the house before
#   and after it.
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
# Input: nums = [3,4,3]
#
# Output: 4
# ```
#
# Explanation:
#
# You cannot rob:
#
# `nums[0] + nums[2]`
# `= 3 + 3`
# `= 6`
#
# because the first and last houses
# are adjacent in the circle.
#
# The maximum amount is:
#
# `nums[1] = 4`
#
# **Example 2:**
#
# ```java
# Input: nums = [2,9,8,3,6]
#
# Output: 15
# ```
#
# Explanation:
#
# You cannot rob:
#
# `nums[0] + nums[2] + nums[4]`
# `= 2 + 8 + 6`
# `= 16`
#
# because `nums[0]` and `nums[4]`
# are adjacent houses.
#
# The maximum amount is:
#
# `nums[1] + nums[4]`
# `= 9 + 6`
# `= 15`
#
# **Constraints:**
#
# - `1 <= nums.length <= 100`
# - `0 <= nums[i] <= 200`

class Solution:
    def rob(self, nums: List[int]) -> int:
        # Special case:
        # If there is only one house, just rob it.
        if len(nums) == 1:
            return nums[0]

        # Houses are in a circle:
        # first house and last house are adjacent,
        # so we cannot rob both.
        #
        # Therefore, try 2 cases:
        #
        # 1. Skip the first house:
        #    nums[1:]
        #
        # 2. Skip the last house:
        #    nums[:-1]
        #
        # Take the better result.
        return max(
            self.helper(nums[1:]),
            self.helper(nums[:-1])
        )

    def helper(self, nums):
        rob1, rob2 = 0, 0

        # rob1 = best amount up to house i - 2
        # rob2 = best amount up to house i - 1
        for n in nums:

            # Two choices:
            #
            # Rob current house:
            # n + rob1
            #
            # Skip current house:
            # keep rob2
            newRob = max(n + rob1, rob2)

            # Move DP values forward
            rob1 = rob2
            rob2 = newRob

        # Best result for this range of houses
        return rob2