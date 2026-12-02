from typing import List

class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res: List[List[int]] = []
        n = len(candidates)

        def dfs(i: int, cur: List[int], total: int) -> None:
            if total == target:
                res.append(cur.copy())
                return
            if i == n or total > target:
                return

            # include current value (only if it won't exceed target)
            if total + candidates[i] <= target:
                cur.append(candidates[i])
                dfs(i + 1, cur, total + candidates[i])
                cur.pop()

            # skip all duplicates of the current value, then exclude
            j = i
            while j + 1 < n and candidates[j] == candidates[j + 1]:
                j += 1
            dfs(j + 1, cur, total)

        dfs(0, [], 0)
        return res
