from collections import Counter, defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 1. Count how many times each number appears
        counts = Counter(nums)  # e.g., {1: 3, 2: 2, 100: 1}
        
        # 2. Flip it: group numbers by their frequency
        freq_groups = defaultdict(list)
        for num, freq in counts.items():
            freq_groups[freq].append(num)
        # e.g., {3: [1], 2: [2], 1: [100]}
        
        # 3. Walk down from the highest frequency to 1
        res = []
        max_freq = max(counts.values())
        for freq in range(max_freq, 0, -1):
            if freq in freq_groups:
                for num in freq_groups[freq]:
                    res.append(num)
                    if len(res) == k:
                        return res