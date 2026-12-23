class Solution:

    def encode(self, strs: List[str]) -> str:
        result = []
        for s in strs:
            for c in s:
                result.append(c)
            result.append("ƒ")
        return "".join(result)

    def decode(self, s: str) -> List[str]:
        result = []
        curr = []
        for c in s:
            if c == "ƒ":
                result.append("".join(curr))
                curr = []
            else:
                curr.append(c)
        return result