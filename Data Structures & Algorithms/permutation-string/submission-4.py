class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        window = len(s1)
        def is_windowvalid(l):
            if Counter(s2[l:l+window]) == Counter(s1):
                return True
            return False
        for l in range(0,len(s2) + 1 - window):
            if not is_windowvalid(l) :
                continue
            return True
        return False

        

    