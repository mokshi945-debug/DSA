class Solution:
    def isPalindrome(self, x: int) -> bool:
        s=""
        for i in str(x):
            s=i+s
        if s==str(x):
            return True
        else:
            return False