class Solution(object):
    def reverseString(self, s):
        n=len(s)
        for i in range(n//2):
            s[i], s[n-1-i] = s[n-1-i],s[i]
    
        """
        :type s: List[str]
        :rtype: None Do not return anything, modify s in-place instead.
        """
        