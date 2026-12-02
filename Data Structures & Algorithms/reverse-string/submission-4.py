class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """

        # Function to swap two indexes
        def swap(i, j):
            temp = s[j]
            s[j] = s[i]
            s[i] = temp  

        # Back index
        j = len(s)-1

        # Indexes seen
        seen = set()


        # Iterate through the array
        for i in range(len(s)//2):

            # If we haven't seen a specific index dont

            
            swap(i,j)
         
            seen.add(i)
            seen.add(j)
            j-=1

        
            
        