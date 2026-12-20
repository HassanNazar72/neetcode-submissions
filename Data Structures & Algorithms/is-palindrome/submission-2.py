class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s)-1
        while left < right:
            while left < right and not self.checkalphanumeric(s[left]):
                left +=1
            while right > left and not self.checkalphanumeric(s[right]):
                right -=1
            if s[left].lower()!= s[right].lower():
                return False
            left +=1
            right -=1
        
        return True

    def checkalphanumeric(self,c):
        return (ord('A') <= ord(c) <= ord('Z') or   # Is c an uppercase letter (65–90)?
        ord('a') <= ord(c) <= ord('z') or   # OR a lowercase letter (97–122)?
        ord('0') <= ord(c) <= ord('9'))     # OR a digit (48–57)?