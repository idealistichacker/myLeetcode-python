import pytest
from src.array.p0027.Solution import Solution


class TestRemoveElement:
    """27. Remove Element 测试用例"""

    def test_example_one(self):
        solution = Solution()
        nums = [3, 2, 2, 3]
        length = solution.removeElement(nums, 3)
        assert length == 2
        assert nums[:length] == [2, 2]

    def test_example_two(self):
        solution = Solution()
        nums = [0, 1, 2, 2, 3, 0, 4, 2]
        length = solution.removeElement(nums, 2)
        assert length == 5
        assert nums[:length] == [0, 1, 3, 0, 4]

    def test_all_elements_removed(self):
        solution = Solution()
        nums = [2, 2, 2]
        length = solution.removeElement(nums, 2)
        assert length == 0

    def test_empty_array(self):
        solution = Solution()
        nums = []
        length = solution.removeElement(nums, 2)
        assert length == 0