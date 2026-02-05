# Write a function to find the longest common prefix string amongst an array of strings.
# If there is no common prefix, return an empty string "".

from typing import List

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
    
        prefix = ""

        for i in range(len(strs[0])): # Percorre toda a primeira string
            for x in strs: # x = cada string

                # Se a posição i está fora do comprimento da string x
                # ou se o caractere x em i é diferente do caractere correspondente em strs[0].
                if i == len(x) or x[i] != strs[0][i] :  
                    return prefix   

            # Se todas as strings possuem o mesmo caractere na posição i, adiciona ao prefixo.
            prefix += strs[0][i]
        
        return prefix

x= Solution()
x.longestCommonPrefix( strs = ["flower","flow","flight"])