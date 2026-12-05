# # Longest Palindromic Substring (2 pointer and take current position as centre)
#
# **MediumTopics**
#
# Given a string `s`,
# return the longest substring of `s`
# that is a palindrome.
#
# A **palindrome** is a string
# that reads the same forward and backward.
#
# If there are multiple palindromic substrings
# with the same maximum length,
# return any one of them.
#
# **Example 1:**
#
# ```java
# Input: s = "ababd"
#
# Output: "bab"
# ```
#
# Explanation:
#
# Both `"aba"` and `"bab"`
# are valid answers.
#
# **Example 2:**
#
# ```java
# Input: s = "abbc"
#
# Output: "bb"
# ```
#
# **Constraints:**
#
# - `1 <= s.length <= 1000`
# - `s` contains only digits and English letters.

class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        resLen = 0

        for i in range(len(s)):
            # Odd length palindrome
            # Example: "aba"
            # Center is one character
            l, r = i, i

            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > resLen:
                    res = s[l:r + 1]
                    resLen = r - l + 1

                # Expand from the center
                l -= 1
                r += 1

            # Even length palindrome
            # Example: "abba"
            # Center is between two characters
            l, r = i, i + 1

            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > resLen:
                    res = s[l:r + 1]
                    resLen = r - l + 1

                # Expand from the center
                l -= 1
                r += 1

        return res