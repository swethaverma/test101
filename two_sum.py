from typing import List


def two_sum(nums: List[int], target: int) -> List[int]:
    """
    Return indices of the two numbers such that they add up to target.
    Uses a single-pass hash map for O(n) time and O(n) space.

    Example:
        >>> two_sum([2,7,11,15], 9)
        [0, 1]
    """
    seen = {}
    for i, n in enumerate(nums):
        complement = target - n
        if complement in seen:
            return [seen[complement], i]
        seen[n] = i
    raise ValueError("No two sum solution")


if __name__ == "__main__":
    # quick sanity tests
    tests = [
        ([2, 7, 11, 15], 9),
        ([3, 2, 4], 6),
        ([3, 3], 6),
    ]
    for nums, target in tests:
        i, j = two_sum(nums, target)
        assert i != j and nums[i] + nums[j] == target, f"Failed for {nums}, {target}"
    print("All tests passed.")
