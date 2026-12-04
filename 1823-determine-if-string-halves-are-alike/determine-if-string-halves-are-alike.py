class Solution(object):
    def halvesAreAlike(self, s):
        vowels = "aeiouAEIOU"
        mid = len(s)//2
        count1 = 0
        count2 = 0
        for i in range(0,mid):
            if s[i] in vowels:
                count1 = count1 + 1
        for i in range(mid, len(s)):
            if s[i] in vowels:
                count2 = count2 + 1
        if count1 == count2:
            return True
        return False

        