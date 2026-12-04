class Solution(object):
    def coinChange(self, coins, amount):
        self.ans = -1
        coins.sort(reverse=True)
        def dfs(permutation, j, coins):

            if sum(permutation) > amount or self.ans != -1:
                return 
            if sum(permutation) == amount:
                self.ans = len(permutation)
                return
            else:
                for i in range(0,len(coins)):
                    dfs(permutation+[coins[i]], i+1, coins)

        
        dfs([],0,coins)
        return self.ans

sol = Solution()
print(sol.coinChange([186,419,83,408], 6249))