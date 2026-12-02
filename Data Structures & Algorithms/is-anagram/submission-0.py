class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        if len(s) == 0 and len(t) == 0:
            return True

        hm1 =  {}
        hm2 = {}
        N = len(s)
        for i in range(N):
            hm1[s[i]] = 1 + hm1.get(s[i],0)
            hm2[t[i]] = 1 + hm2.get(t[i],0)
        return hm1 == hm2
            

        
        