import heapq

class KthLargest:
    def __init__(self, k: int, nums: List[int]):
       self.k = k
       self.arr = []
       for num in nums:
        self.add(num)

    def add(self, val: int) -> int:
        if len(self.arr) < self.k:
            print(f'Pushing val: {val}')
            heapq.heappush(self.arr, val)
        else:
            if self.arr[0] < val:
                print(f'Popping val: {self.arr[0]}')
                heapq.heappop(self.arr)
                print(f'Pushing val after pop: {val}')
                heapq.heappush(self.arr, val)
        return self.arr[0]







        
