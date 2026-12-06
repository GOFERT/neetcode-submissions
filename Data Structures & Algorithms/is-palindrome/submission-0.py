class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ''.join(s.split()).lower()
        i = 0
        j = len(s)-1
        while i < j:
            if not(s[i].isalnum()):
                i += 1
            elif not(s[j].isalnum()):
                j -= 1

            elif s[i] == s[j]:
                i += 1
                j -= 1
            elif s[i] != s[j]:
                return False
        return True
