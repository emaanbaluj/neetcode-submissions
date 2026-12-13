class Solution:
    def countSubstrings(self, s: str) -> int:
        
        n = len(s)

        # Create a 2D DP array, filled with 0s.
        # dp[start][end] = the length of s[start..end] if it's a palindrome,
        dp = [[0] * n for _ in range(n)]
        total = 0
        # Fill diagonals with 1s, where start and end are the same
        # Every induvidual letter by itself is a palindrom so increment total by 1
        for x in range(n):
            dp[x][x] = 1
            total += 1

        # Go backwards, because the inside (start + 1) has to be worked out
        # before the outside.
        # For abba: "bb" (start = 1) is done before "abba" (start = 0)
        for start in range(n - 1, -1, -1):
            # Check each letter after start.
            # start = 3: nothing comes after it
            # start = 2: "ba"
            # start = 1: "bb", "bba"
            # start = 0: "ab", "abb", "abba"
            for end in range(start + 1, n):

                # Neighbours have no inside, so they only need to match.
                # "bb" -> match, save 2 and count it -> total = 5
                # "ab" -> no match, stays 0
                if end - start == 1 and s[start] == s[end]:
                    dp[start][end] = 2
                    total += 1

                # Longer: the inside must be a palindrome AND the outer
                # letters must match.
                # "abba" -> inside "bb" is 2, a == a, save 4 -> total = 6
                # "abb"  -> inside "b" is 1, but a != b, stays 0
                elif dp[start + 1][end - 1] != 0 and s[start] == s[end]:
                    dp[start][end] = dp[start + 1][end - 1] + 2
                    total += 1

        # For abba: 4 single letters + "bb" + "abba" = 6
        return total

                




        