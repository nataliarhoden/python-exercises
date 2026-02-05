# Given two strings needle and haystack, return the index of the first occurrence of needle in haystack, or -1 if needle is not part of haystack.

class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        
        # Exemplo: haystack = 'hello' e needle = 'll' -> 5 + 1 - 2 = 4
        for i in range(len(haystack) + 1 - len(needle)): # Termina enquanto "cabe" needle em haystack

            # Acessa haystack do indice i até i + len(needle) 
            if haystack[i: i + len(needle)] == needle: 
                return i
        
        return -1

x = Solution()
x.strStr(haystack = "hello", needle = "ll")