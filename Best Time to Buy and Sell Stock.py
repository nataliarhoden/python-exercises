# You are given an array prices where prices[i] is the price of a given stock on the ith day.
# You want to maximize your profit by choosing a single day to buy one stock and choosing a different day in the future to sell that stock.
# Return the maximum profit you can achieve from this transaction. If you cannot achieve any profit, return 0.

class Solution:
    def maxProfit(self, prices: list[int]) -> int:

        r = 0
        compra, lucro = float('inf'), 0  # Inicializa 'compra' com um valor alto e 'venda' com 0

        for i in range(len(prices)):
            if prices[i] < compra:
                compra = prices[i]  # Atualiza o menor preço de compra
            elif prices[i] - compra > lucro:
                lucro = prices[i] - compra  # Atualiza o lucro máximo se for maior
        
        return lucro if lucro > 0 else 0

x = Solution()
x.maxProfit(prices=[7, 1, 5, 3, 6, 4])
