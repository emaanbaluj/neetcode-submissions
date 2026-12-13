class Solution:
    def countSubstrings(self, s: str) -> int:
        
        n = len(s)

        # Create a 2D DP array, filled with 0s.
        # dp[start][end] = the length of s[start..end] if it's a palindrome,
        dp = [[0] * n for _ in range(n)]
        total = 0
        # Fill diagonals with 1s, where start and end are the same
        for x in range(n):
            dp[x][x] = 1
            total += 1

        

        for start in range(n-1,  -1 , -1):
            for end in range(start + 1, n):

                

                

                if end - start == 1 and s[start]  == s[end]:
                    dp[start][end] = 2
                    total += 1

                if dp[start+1][end-1] != 0 and s[start] == s[end]:
                    dp[start][end] = dp[start+1][end-1] + 2
                    total += 1

        return total

                




        