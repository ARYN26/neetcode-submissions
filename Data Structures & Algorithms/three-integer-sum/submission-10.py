class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        hashmap = {}
        res = set()

        for i in range(n):
            for j in range(i + 1, n):
                val = -(nums[i] + nums[j])
                if val in hashmap and hashmap[val] != i and hashmap[val] != j:
                    res.add(tuple(sorted([nums[i], nums[j], val])))
                if nums[j] not in hashmap:
                    hashmap[nums[j]] = j
            if nums[i] not in hashmap:
                hashmap[nums[i]] = i

        return [list(t) for t in res]