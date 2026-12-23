class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        countMap = {}
        freq = [[] for i in range(len(nums) + 1)]

        #key -> number itself : value -> times it appears
        for num in nums:
            countMap[num] = 1 + countMap.get(num, 0)
        
        #populate freq map, by reversing key and value
        #freq -> key -> actual number: value -> numbers appearance
        for cnt, num in countMap.items():
            freq[num].append(cnt)
        
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res
