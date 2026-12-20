class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        tempS = [0] * 26

        for char in s1:
            tempS[ord(char) - ord("a")] += 1

        L, R = 0, len(s1)
        
        while R <= len(s2):
            tempT = [0] * 26
            for char in s2[L:R]:
                tempT[ord(char) - ord("a")] += 1
            
            if tempS == tempT:
                return True
            else:
                L += 1
                R += 1
        return False





