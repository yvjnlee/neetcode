class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r = 0, len(nums)-1

        while l <= r:
            ptr = (l+r) // 2
            if nums[ptr]==target:
                return ptr

            if nums[l] <= nums[ptr]:
                if target > nums[ptr] or target < nums[l]:
                    l=ptr+1
                else:
                    r=ptr-1
            else:
                if target < nums[ptr] or target > nums[r]:
                    r=ptr-1
                else:
                    l=ptr+1

        return -1