class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}

        for s in strs:
            sorted_strs = ''.join(sorted(s))
            if sorted_strs not in map:
                map[sorted_strs] = [s]
            else:
                map[sorted_strs].append(s)
        return list(map.values())