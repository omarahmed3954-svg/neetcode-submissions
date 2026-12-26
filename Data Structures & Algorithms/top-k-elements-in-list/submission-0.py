class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        stored = {}

        nums = sorted(nums)

        for i in range(len(nums)):
            stored[nums[i]] = stored.get(nums[i], 0) + 1

        stored = dict(sorted(stored.items(), key= lambda item: item[1], reverse= True))

        values = stored.keys()
        biggest_number = list(values)[:k]
        return biggest_number[::-1]