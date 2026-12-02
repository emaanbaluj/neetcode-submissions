class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Create Hashmap for s (key : char, value : count)
        s_map = Counter(s)

        for c in t:
            s_map[c] -=1

        for val in s_map.values():
            if val != 0:
                return False

        return True
        