class Solution:
    def minWindow(self, s: str, t: str) -> str:
        result = ""
        resLen = float("inf")

        window = defaultdict(int)
        counter = Counter(t)
        need = len(counter)
        have = 0

        l = 0
        for r in range(len(s)):
            window[s[r]] += 1
            if window[s[r]] == counter[s[r]]:
                have += 1
            
            while have == need:
                if (r - l + 1) < resLen:
                    result = s[l:r+1]
                    resLen = (r - l + 1)

                if window[s[l]] == counter[s[l]]:
                    have -= 1
                window[s[l]] -= 1
                l += 1
        
        return result