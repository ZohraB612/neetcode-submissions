class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = {}
        for letter in t:
            need[letter] = need.get(letter, 0) + 1

        counts = {}
        left = 0
        missing = len(t)
        best = float("inf")
        best_left = 0

        for right in range(len(s)):
            counts[s[right]] = counts.get(s[right], 0) + 1
            if counts[s[right]] <= need.get(s[right], 0):
                missing -= 1
            while missing == 0:
                if right - left + 1 < best:
                    best = right - left + 1
                    best_left = left
                counts[s[left]] = counts[s[left]] - 1
                if counts[s[left]] < need.get(s[left], 0):
                    missing += 1
                left += 1
        
        if best == float("inf"):
            return ""
        
        return s[best_left: best_left + best]