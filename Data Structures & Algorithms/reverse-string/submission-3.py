class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """

        def swap(i, j):
            temp = s[j]
            s[j] = s[i]
            s[i] = temp

            

        j = len(s)-1
        seen = set()

        for i in range(len(s)//2):
            print("before:", s)
            print("val i:", s[i],"val j:", s[j])

            if i not in seen and j not in seen:
                swap(i,j)
            print("after:", s)
            
            seen.add(i)
            seen.add(j)
            j-=1

        
            
        