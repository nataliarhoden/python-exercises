# Given a string s consisting of words and spaces, return the length of the last word in the string.
# A word is a maximal substring consisting of non-space characters only.

class Solution:
    def lengthOfLastWord(self, s: str) -> int:

        tamanho = 0
        tamanho_atual = 0

        for i in reversed(s):       
            if i != ' ':
                tamanho += 1
                
            elif tamanho > 0:  # Para o loop se já começou a contar uma palavra.
                break
        
        return tamanho

x = Solution()
x.lengthOfLastWord(s="Hello World")