class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # Brute Force Solution
        maga_list = list(magazine)
        count = 0 


        for char in ransomNote:
            if char in maga_list:
                count+=1
                maga_list.remove(char)


        return count == len(ransomNote)


    