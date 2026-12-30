class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        runningSum=0
        arr=[]
        for i in range(0,len(nums)):
            runningSum += nums[i]
            arr.append(runningSum)
        return arr