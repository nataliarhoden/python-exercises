# Given two strings s and t, return true if s is a subsequence of t, or false otherwise.
# A subsequence of a string is a new string that is formed from the original string by deleting some (can be none) of the characters without disturbing the relative positions of the remaining characters. 
# (i.e., "ace" is a subsequence of "abcde" while "aec" is not).

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:

        x = 0
        igual = ''

        for i in range(len(t)):
            if x < len(s) and t[i] == s[x]:
                igual += s[x]
                x += 1
                
        if igual == s:
            return True
        else:
            return False



x = Solution()
x.isSubsequence(s = "abc", t = "ahbgdc")
        