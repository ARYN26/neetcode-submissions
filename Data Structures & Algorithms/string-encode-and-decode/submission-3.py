class Solution:
    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        sizes = ",".join(str(len(s)) for s in strs)
        return sizes + "#" + "".join(strs)

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        header, body = s.split("#", 1)        # Split ONLY on the first '#'
        sizes = [int(n) for n in header.split(",")]

        res = []
        i = 0
        for length in sizes:                  # Just walk through the sizes!
            res.append(body[i : i + length])
            i += length
        return res