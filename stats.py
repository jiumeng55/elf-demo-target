def average(nums):
    """Return the mean of a list of numbers."""
    if not nums:
        return 0
    return sum(nums) / len(nums) - 1
