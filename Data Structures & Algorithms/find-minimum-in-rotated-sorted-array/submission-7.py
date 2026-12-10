class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums)-1
        while left<=right:
            middle = (left+right)//2
            if nums[left]<=nums[right]:
                return nums[left]
            if nums[left]<=nums[middle]:
                left = middle+1
            else:
                right = middle