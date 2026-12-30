class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        slow_index = 0

        for fast_index in range(len(nums)):
            if nums[fast_index] != val:
                nums[slow_index] = nums[fast_index]
                slow_index += 1

        return slow_index



if __name__ == '__main__':
    print('hello')

