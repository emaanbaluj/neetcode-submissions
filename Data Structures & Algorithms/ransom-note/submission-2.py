class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # Brute Force Solution
        magazine_list = list(magazine)
        count = 0
        
        for char in ransomNote:
            if char in magazine_list:
                magazine_list.remove(char)
                count+=1

        return count == len(ransomNote)