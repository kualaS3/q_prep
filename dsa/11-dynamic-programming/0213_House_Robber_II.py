class Solution:
    def rob_range(self, nums, start, end):
        prev2, prev1 = 0, 0
        for i in range(start, end): 
            prev2, prev1 = prev1, max(prev1, prev2 + nums[i])
            # so prev2 becomes prev1, prev1 becomes the newmax
        return prev1

    def rob(self, nums):
        if len(nums) == 1:
            return nums[0]
        return max(self.rob_range(nums, 0, len(nums) - 1),
                self.rob_range(nums, 1, len(nums)))
                # max(skip last house, skip first house)
