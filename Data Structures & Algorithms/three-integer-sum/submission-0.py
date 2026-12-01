class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = []
        nums.sort()
        for i in range(n - 2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            first = nums[i]
            l = i + 1
            r = n - 1
            while l < r:
                if first + nums[l] + nums[r] == 0:
                    res.append([first, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
                elif first + nums[l] + nums[r] < 0:
                    l += 1
                else:
                    r -= 1
        
        return res