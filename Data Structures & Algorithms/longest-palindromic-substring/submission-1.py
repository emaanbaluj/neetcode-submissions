class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)

        # Create a 2D DP array, filled with 0s.
        # dp[start][end] = the length of s[start..end] if it's a palindrome,
        # or 0 if it isn't.
        # For abba: dp[1][2] = 2 ("bb"), dp[0][1] = 0 ("ab")
        dp = [[0] * n for _ in range(n)]

        # Fill the diagonal with 1s, where start and end are the same index.
        # This is because a substring from x to x is a single letter,
        # which is always a palindrome of length 1.
        for x in range(n):
            dp[x][x] = 1

        # The longest palindrome so far. Start with the first letter, in case
        # nothing longer is found, e.g. "abc" returns "a"
        best = s[0:1]

        # Start from the end (n - 1) and go backwards, because the inside
        # (start + 1) has to be worked out before the outside.
        # For abba: start is a, then b, then b, then a
        for start in range(n - 1, -1, -1):
            # Check each letter after start
            # 1st iteration (a): nothing comes after it
            # 2nd iteration (b): "ba"
            # 3rd iteration (b): "bb", "bba"
            # 4th iteration (a): "ab", "abb", "abba"
            for end in range(start + 1, n):

                # Edge case: neighbouring letters have no inside to check,
                # so they only need to match.
                # "bb" -> match, save 2
                # "ab" -> no match, stays 0
                if end - start == 1 and s[start] == s[end]:
                    dp[start][end] = 2

                # Longer substrings: the outer letters must match AND the
                # inside must already be a palindrome.
                # "abba" -> a == a, inside "bb" is 2, so save 2 + 2 = 4
                # "abca" -> a == a, but inside "bc" is 0, so it stays 0
                elif s[start] == s[end] and dp[start + 1][end - 1] != 0:
                    # + 2 for the two outer letters
                    dp[start][end] = dp[start + 1][end - 1] + 2

                # If this palindrome is the longest so far, save its letters.
                # end + 1 because a slice stops just before the second number.
                # For abba: best goes "a" -> "bb" -> "abba"
                if dp[start][end] > len(best):
                    best = s[start : end + 1]

        return best