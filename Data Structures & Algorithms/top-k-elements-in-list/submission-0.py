class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # we want to find k most frequent elements, so we need to use the heap data structure. so what kind of data we need to append to heap? [freq, element] so that the heap recognize the priority with the 1st element in the list.
        from heapq import heappush, heappop
        res = []
        freq = {}
        freq_heap = []
        for num in nums:
            freq[num] = 1 + freq.get(num, 0)
        for num in freq : 
            heappush(freq_heap, (-freq[num], num))
        for i in range(k):
            res.append(heappop(freq_heap)[1])
        
        return res