class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        total=0
        n=len(nums)
        for i in range(n):
            minv=nums[i]
            maxv=nums[i]
            for j in range(i,n):
                if maxv<nums[j]:
                    maxv=nums[j]
                elif nums[j]<minv:
                    minv=nums[j]
                total+=maxv-minv
        return total
