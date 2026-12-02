class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        def dfs(index, comb):
            if index > n:
                if len(comb) == k:
                    res.append(comb[::])
                return 

            comb.append(index)
            dfs(index+1, comb)
            comb.pop()
            dfs(index+1,comb)

        dfs(1,[])
        return res



