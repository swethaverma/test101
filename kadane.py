from typing import List, Tuple


def kadane(nums: List[int]) -> Tuple[int, int, int]:
    """
    Kadane's algorithm: returns the maximum subarray sum and (start, end) indices (inclusive).
    Raises ValueError on empty input.

    Returns:
        (max_sum, start_index, end_index)
    """
    if not nums:
        raise ValueError("nums must be a non-empty list")

    max_ending = nums[0]
    max_so_far = nums[0]
    start = end = s = 0

    for i in range(1, len(nums)):
        if max_ending + nums[i] < nums[i]:
            max_ending = nums[i]
            s = i
        else:
            max_ending += nums[i]

        if max_ending > max_so_far:
            max_so_far = max_ending
            start = s
            end = i

    return max_so_far, start, end


if __name__ == "__main__":
    # quick self-tests
    tests = [
        ([-2, -3, 4, -1, -2, 1, 5, -3], 7, 2, 6),
        ([1, 2, 3], 6, 0, 2),
        ([-1, -2, -3], -1, 0, 0),
        ([5, -1, 5], 9, 0, 2),
    ]

    for nums, exp_sum, exp_s, exp_e in tests:
        got_sum, got_s, got_e = kadane(nums)
        assert got_sum == exp_sum and got_s == exp_s and got_e == exp_e, (
            f"Failed for {nums}: got {(got_sum, got_s, got_e)} expected {(exp_sum, exp_s, exp_e)}"
        )
    print("All tests passed.")
