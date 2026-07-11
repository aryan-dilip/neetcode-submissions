class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        N = len(coins)
        cache = [0] * (amount + 1)
        cache[0] = 1
        
        for coin in coins:
            for amt in range(coin, amount + 1):
                if coin <= amt:
                    cache[amt] = (
                        cache[amt] +
                        cache[amt - coin]
                    )
        
        return cache[amount]
