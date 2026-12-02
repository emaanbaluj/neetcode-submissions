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




        # Iterate through the array only up until halfway
        for i in range(len(s)//2):

            

            # Swap indexes at i, j
            swap(i,j)

            # Decrement
            j-=1

        
            
        