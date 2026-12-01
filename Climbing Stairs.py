# # Climbing Stairs (Bottom-Up DP)
#
# **EasyTopics**
#
# You are given an integer `n`
# representing the number of steps
# needed to reach the top of a staircase.
#
# You can climb either:
#
# - `1` step at a time
# - `2` steps at a time
#
# Return the number of distinct ways
# to climb to the top of the staircase.
#
# **Example 1:**
#
# ```java
# Input: n = 2
#
# Output: 2
# ```
#
# Explanation:
#
# 1. `1 + 1 = 2`
# 2. `2 = 2`
#
# **Example 2:**
#
# ```java
# Input: n = 3
#
# Output: 3
# ```
#
# Explanation:
#
# 1. `1 + 1 + 1 = 3`
# 2. `1 + 2 = 3`
# 3. `2 + 1 = 3`
#
# **Constraints:**
#
# - `1 <= n <= 45`

class Solution:
    def climbStairs(self, n: int) -> int:
        # Bottom-up solution
        #
        # From any step, we can move:
        # - 1 step
        # - 2 steps
        #
        # So the number of ways from the current step
        # equals:
        #
        # ways(current + 1) + ways(current + 2)
        #
        # Example:
        # ways from step 2 to step 5
        # = ways from step 3 to step 5
        # + ways from step 4 to step 5

        # one = number of ways from the next step
        # two = number of ways from two steps ahead
        one, two = 1, 1

        for i in range(n - 1):
            temp = one

            # Current ways = next step ways + two-step ways
            one = one + two

            # Move the previous value forward
            two = temp

        return one