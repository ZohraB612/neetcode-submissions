class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        need = {}
        for letter in s1:
            need[letter] = need.get(letter, 0) + 1

        counts = {}
        left = 0

        for right in range(len(s2)):
            counts[s2[right]] = counts.get(s2[right], 0) + 1

            while counts[s2[right]] > need.get(s2[right], 0):
                counts[s2[left]] = counts.get(s2[left], 0 ) - 1
                left = left + 1

            if right - left + 1 == len(s1):
                return True

        return False