class Solution:
    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            hash_idx = s.find("#", i)         # Find the next '#' starting from i
            length = int(s[i:hash_idx])       # Read the number before '#'
            start = hash_idx + 1              # Word starts right after '#'
            end = start + length              # Word ends 'length' chars later
            res.append(s[start:end])
            i = end                           # Jump to the next word
        return res