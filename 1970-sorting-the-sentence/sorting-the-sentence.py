class Solution(object):
    def sortSentence(self, s):
        words = s.split()
        ans = []
        for i in range(len(words) + 1):
            for w in words:
                if int(w[-1]) == i:
                    ans.append(w[:-1])
                    break
        return " ".join(ans)
        