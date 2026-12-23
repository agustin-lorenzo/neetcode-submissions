class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        result = 0
        window = defaultdict(int)

        l = 0
        for r in range(len(s)):
            window[s[r]] += 1
            while (r - l + 1) - max(window.values()) > k:
                window[s[l]] -= 1
                l += 1
            
            result = max((r - l + 1), result)
        
        return result