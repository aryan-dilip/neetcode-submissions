class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        cache = [1e9] * (amount + 1)
        cache[0] = 0

        for coin in coins:
            for amt in range(coin, amount + 1):
                cache[amt] = min(
                    cache[amt], cache[amt - coin] + 1
                )

        return cache[amount] if cache[amount] != 1e9 else -1