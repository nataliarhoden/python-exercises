# Given a roman numeral, convert it to an integer.

class Solution:
    def romanToInt(self, s: str) -> int:

        romanos = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
        }

        total = 0

        for i in range(len(s) - 1):
            if romanos[s[i]] < romanos[s[i + 1]]: # romanos[s[i]] = Acessa o valor na posição i da string s em romanos.
                total -= romanos[s[i]]
            else:
                total += romanos[s[i]]

        total += romanos[s[-1]] # Soma o último número

        return total

x = Solution()
x.romanToInt(s = "III")
        