class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # # Create Hashmap for s (key : char, value : count)
        # s_map = Counter(s)

        # for c in t:
        #     s_map[c] -=1

        # for val in s_map.values():
        #     if val != 0:
        #         return False

        # return True

        if len(s) != len(t):
            return False

        count = [0] * 26

        for i in range(len(t)):
            count[ord(s[i]) - ord('a')] +=1
            count[ord(t[i]) - ord('a')] -=1

        
        for value in count:
            if value != 0:
                return False
        return True


    
        